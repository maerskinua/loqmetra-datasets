"""Генератор учебного набора LOQMETRA v2 — полностью синтетический склад.

Склад моделируется день за днём: заказы клиентов, отгрузки по наличию (частичные и повторные),
отмены, закупки по точке заказа, приёмка с входным контролем, размещение, комплектация, упаковка,
контроль качества, перевозка, возвраты, жалобы, инвентаризации, смены с переработками, затраты и бюджет.

Все данные вымышлены. Результат детерминирован: один и тот же SEED даёт побайтно те же файлы.
Генератор не импортирует код приложения LOQMETRA.

Запуск:  python generate.py  [папка вывода, по умолчанию out рядом с генератором]
"""
import csv
import math
import os
import random
import sys
from collections import defaultdict
from datetime import date, datetime, timedelta
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

SEED = 20261024
START = date(2024, 10, 1)
END = date(2026, 9, 30)
SNAPSHOT_END = datetime(2026, 9, 30, 23, 59, 59)
WAREHOUSES = ('WH01', 'WH02')
CURRENCY = 'EUR'
UOM = os.environ.get('LOQMETRA_SAMPLE_UOM', 'шт.')   # для публичного примера в архиве выпуска CI задаёт 'pcs'
SHIFT_START, SHIFT_END, BREAK_MIN = (7, 0), (15, 30), 30      # 7:00–15:30, перерыв 30 минут: 8 оплаченных часов
PATTERNS = ('stable', 'seasonal', 'intermittent', 'growing', 'new', 'discontinued', 'zero', 'volatile')
PER_PATTERN = 18
TRAP_SKUS = {  # Ловушки XYZ: месячный спрос чередуется a, b — CV (ddof=0) = |a−b| / (a+b) точно
    'SKU0901': (30, 10),   # CV = 0,5 ровно: X при ddof=0, Y при ddof=1
    'SKU0902': (31, 10),   # CV = 0,512…: Y
    'SKU0903': (20, 0),    # CV = 1,0 ровно: Y при ddof=0, Z при ddof=1
    'SKU0904': (21, 0),    # среднее 10,5, CV = 1,0 ровно: тот же случай на другом уровне
    'SKU0905': (40, 39),   # CV ≈ 0,0127: заведомо X
    'SKU0906': (60, 0),    # CV = 1,0 при большом объёме
}
CARRIERS = {  # стандартный срок, тариф: база, за км, за кг, надёжность (доля без задержки)
    'CAR1': (1, Decimal('4.50'), Decimal('0.018'), Decimal('0.35'), 0.95),
    'CAR2': (2, Decimal('3.20'), Decimal('0.012'), Decimal('0.28'), 0.90),
    'CAR3': (2, Decimal('3.80'), Decimal('0.010'), Decimal('0.30'), 0.82),
    'CAR4': (3, Decimal('2.60'), Decimal('0.008'), Decimal('0.22'), 0.88),
}
ERRORS = ('short_pick', 'label', 'damage', 'wrong_item')
ERROR_WEIGHTS = (45, 25, 18, 12)          # неравномерно: для анализа Парето
RETURN_REASONS = ('damaged', 'wrong_item', 'not_needed', 'quality')
COMPLAINT_CATEGORIES = ('late_delivery', 'damaged', 'wrong_item', 'incomplete', 'other')
CANCEL_REASONS = ('customer_request', 'duplicate_order', 'price_change')
REJECT_REASONS = ('damaged', 'wrong_spec', 'expired_label')
COST_TYPES = {'rent': Decimal('9500'), 'energy': Decimal('2100'), 'equipment': Decimal('1500'), 'other': Decimal('800')}

rng = random.Random(SEED)
CENT = Decimal('0.01')


def money(x):
    return Decimal(x).quantize(CENT, rounding=ROUND_HALF_UP)


def iso(d):
    return d.isoformat(timespec='seconds') if isinstance(d, datetime) else d.isoformat()


def days(start, end):
    d = start
    while d <= end:
        yield d
        d += timedelta(days=1)


def is_workday(d):
    return d.weekday() < 5


def add_workdays(d, n):
    while n > 0:
        d += timedelta(days=1)
        if is_workday(d):
            n -= 1
    return d


def next_workday(d):
    while not is_workday(d):
        d += timedelta(days=1)
    return d


def month_index(d):
    return (d.year - START.year) * 12 + d.month - START.month


def at(d, hour, minute=0):
    return datetime(d.year, d.month, d.day) + timedelta(hours=hour, minutes=minute)


def poisson(lam):
    """Случайное число событий с средним lam (алгоритм Кнута)."""
    limit, k, product = math.exp(-lam), 0, rng.random()
    while product > limit:
        k += 1
        product *= rng.random()
    return k


def round_to(dt, minutes):
    seconds = minutes * 60
    stamp = int((dt - datetime(2000, 1, 1)).total_seconds())
    return datetime(2000, 1, 1) + timedelta(seconds=-(-stamp // seconds) * seconds)


# ───────────────────────── Справочники ─────────────────────────

def build_master():
    suppliers = []
    for i in range(1, 13):
        declared = rng.choice((5, 7, 8, 10, 12, 14))
        reliability = rng.choice((0.95, 0.9, 0.85, 0.75, 0.6))   # доля поставок без опоздания
        bias = rng.choice((0, 0, 0, 1, 2))                       # систематическое смещение фактического срока
        suppliers.append(dict(SupplierID=f'SUP{i:02d}', SupplierName=f'Synthetic supplier {i:02d}', LeadTimeDays=declared,
                              Currency=CURRENCY, _rel=reliability, _bias=bias, _reject=rng.choice((0.01, 0.03, 0.06))))
    products = []
    n = 0
    for pattern in PATTERNS:
        for _ in range(PER_PATTERN):
            n += 1
            sku = f'SKU{n:04d}'
            cost = money(rng.uniform(1.5, 48))
            launch = START if pattern != 'new' else date(2026, rng.choice((3, 4, 5)), 1)
            products.append(dict(SKU=sku, ProductName=f'Synthetic item {n:03d}', Category=f'CAT{rng.randint(1, 6)}',
                                 SupplierID=rng.choice(suppliers)['SupplierID'], UnitCost=cost, UnitPrice=money(cost * Decimal(rng.uniform(1.35, 1.9))),
                                 UnitOfMeasure=UOM, WeightKg=Decimal(str(round(rng.uniform(0.1, 6.0), 2))), LaunchDate=launch, Currency=CURRENCY,
                                 _pattern=pattern, _base=rng.uniform(20, 340), _line=rng.choice((4, 6, 8, 10, 12, 20, 24)),
                                 _stop=date(2026, 3, 31) if pattern == 'discontinued' else None))
    for sku, (a, b) in TRAP_SKUS.items():
        cost = money(rng.uniform(5, 20))
        products.append(dict(SKU=sku, ProductName=f'Synthetic boundary item {sku[-3:]}', Category='CAT9', SupplierID='SUP01',
                             UnitCost=cost, UnitPrice=money(cost * Decimal('1.5')), UnitOfMeasure=UOM, WeightKg=Decimal('0.50'),
                             LaunchDate=START, Currency=CURRENCY, _pattern='trap', _base=(a + b) / 2, _line=1, _stop=None, _trap=(a, b)))
    customers = []
    for i in range(1, 41):
        customers.append(dict(CustomerID=f'CUST{i:03d}', _km=rng.choice((15, 40, 75, 120, 180, 260, 340)),
                              _carrier=rng.choice(tuple(CARRIERS)), _wh=WAREHOUSES[i % 2]))
    employees = []
    for i in range(1, 31):
        employees.append(dict(EmployeeID=f'EMP{i:02d}', EmployeeName=f'Synthetic employee {i:02d}',
                              HourlyRate=money(rng.uniform(16.5, 24)), Currency=CURRENCY, _wh=WAREHOUSES[(i - 1) // 15],
                              _speed=rng.uniform(0.8, 1.25)))
    return suppliers, products, customers, employees


def monthly_mean(p, d):
    """Ожидаемый спрос SKU в месяц d (сумма по обоим складам)."""
    m = month_index(d)
    pattern, base = p['_pattern'], p['_base']
    if d < p['LaunchDate'] or (p['_stop'] and d > p['_stop']) or pattern == 'zero':
        return 0.0
    if pattern == 'seasonal':
        return base * (1 + 0.6 * math.sin(2 * math.pi * (d.month - 3) / 12))
    if pattern == 'growing':
        return base * (0.5 + 1.2 * m / 23)
    if pattern == 'intermittent':
        return base * 0.25
    return base


# ───────────────────────── Склад по дням ─────────────────────────

class Sim:
    def __init__(self):
        self.suppliers, self.products, self.customers, self.employees = build_master()
        self.sup = {s['SupplierID']: s for s in self.suppliers}
        self.prod = {p['SKU']: p for p in self.products}
        self.tables = defaultdict(list)
        self.onhand = {(w, p['SKU']): 0 for w in WAREHOUSES for p in self.products}
        self.week_in = defaultdict(int)
        self.week_out = defaultdict(int)
        self.open_lines = {w: [] for w in WAREHOUSES}         # строки к отгрузке: dict с остатком
        self.on_order = defaultdict(int)                      # (wh, sku) → заказано у поставщика и не получено
        self.arrivals = defaultdict(list)                     # дата → [(строка закупки, плановое количество)]
        self.counter = defaultdict(int)
        self.locations = {}
        self.ordered_by_month = defaultdict(int)              # (sku, месяц) → спрос (без отменённых строк)
        self.backlog = defaultdict(int)                       # (wh, sku) → неотгруженный остаток строк
        self.forecasted = set()
        self._setup_locations_and_stock()

    def next_id(self, prefix, width=6):
        self.counter[prefix] += 1
        return f'{prefix}{self.counter[prefix]:0{width}d}'

    def share(self, wh):
        return 0.6 if wh == 'WH01' else 0.4

    def _setup_locations_and_stock(self):
        for w in WAREHOUSES:
            for i, p in enumerate(self.products):
                zone = 'ABC'[min(2, i % 7 // 3)]
                loc = f'{w}-{zone}-{i + 1:03d}'
                typical = max(30, monthly_mean(p, START) or p['_base']) * self.share(w)
                capacity = int(math.ceil(typical * rng.choice((1.3, 1.6, 2.0, 2.4)) / 10) * 10)
                self.locations[(w, p['SKU'])] = loc
                self.tables['Locations'].append(dict(LocationID=loc, WarehouseID=w, Zone=zone, Capacity=capacity, CapacityUnit=UOM))
                if p['LaunchDate'] <= START and p['_pattern'] != 'zero':
                    self.onhand[(w, p['SKU'])] = int(round(monthly_mean(p, START) * self.share(w) * 0.9))
                elif p['_pattern'] == 'zero':
                    self.onhand[(w, p['SKU'])] = rng.choice((0, 20, 40, 60))          # залежавшийся товар без спроса
        self.opening = dict(self.onhand)
        self.week_open = dict(self.onhand)

    # ── заказы клиентов ──
    def new_orders(self, d):
        for w in WAREHOUSES:
            lines = []
            for p in self.products:
                if p['_pattern'] == 'trap':
                    if w == 'WH01' and d == next_workday(date(d.year, d.month, 10)):
                        a, b = p['_trap']
                        qty = a if month_index(d) % 2 == 0 else b
                        if qty:
                            lines.append((p, qty))
                    continue
                mean = monthly_mean(p, d) * self.share(w) / 21.7      # единиц в рабочий день
                if mean <= 0:
                    continue
                volatile = p['_pattern'] in ('volatile', 'intermittent')
                multipliers = (1, 1, 2, 4, 6) if volatile else (1, 1, 1, 2)
                rate = mean / (p['_line'] * sum(multipliers) / len(multipliers))   # строк в день, распределение Пуассона
                for _ in range(poisson(rate)):
                    lines.append((p, p['_line'] * rng.choice(multipliers)))
            rng.shuffle(lines)
            while lines:
                size = rng.choice((1, 1, 2, 2, 3, 4))
                take, lines = lines[:size], lines[size:]
                customer = rng.choice([c for c in self.customers if c['_wh'] == w])
                order_id = self.next_id('ORD')
                promised_ship = add_workdays(d, 2)
                transit = CARRIERS[customer['_carrier']][0]
                promised_delivery = promised_ship + timedelta(days=transit)
                for n, (p, qty) in enumerate(take, 1):
                    line_id = f'{order_id}-{n}'
                    cancelled = p['_pattern'] != 'trap' and rng.random() < 0.02   # ловушки XYZ не отменяются: их ряд точный
                    row = dict(OrderLineID=line_id, OrderID=order_id, CustomerID=customer['CustomerID'], SKU=p['SKU'], WarehouseID=w,
                               OrderDate=d, PromisedShipDate=promised_ship, PromisedDeliveryDate=promised_delivery, OrderedQuantity=qty,
                               UnitPrice=p['UnitPrice'], Currency=CURRENCY, Status='Open', CancellationReason='')
                    self.tables['Orders'].append(row)
                    if cancelled:
                        row['Status'] = 'Cancelled'
                        row['CancellationReason'] = rng.choice(CANCEL_REASONS)
                        continue
                    self.ordered_by_month[(p['SKU'], month_index(d))] += qty
                    self.backlog[(w, p['SKU'])] += qty
                    self.open_lines[w].append(dict(row=row, remaining=qty, customer=customer, shipped=0, shipments=0))

    # ── закупки по понедельникам ──
    def replenish(self, d):
        by_supplier = defaultdict(list)
        for w in WAREHOUSES:
            for p in self.products:
                if p['_pattern'] == 'zero' or (p['_stop'] and d > p['_stop'] - timedelta(days=30)):
                    continue
                if d < p['LaunchDate'] - timedelta(days=21):
                    continue
                horizon = max(monthly_mean(p, d), monthly_mean(p, min(END, d + timedelta(days=30))))
                if p['_pattern'] == 'trap':
                    horizon = max(p['_trap']) * (1 if w == 'WH01' else 0)
                daily = horizon * (self.share(w) if p['_pattern'] != 'trap' else 1) / 30
                lead = self.sup[p['SupplierID']]['LeadTimeDays']
                rop = daily * (lead + 7) * 1.25
                target = rop + daily * 21
                position = self.onhand[(w, p['SKU'])] + self.on_order[(w, p['SKU'])] - self.backlog[(w, p['SKU'])]
                if daily > 0 and position < rop:
                    qty = int(math.ceil((target - position) / 10) * 10)
                    by_supplier[(w, p['SupplierID'])].append((p, qty))
        for (w, sid), lines in sorted(by_supplier.items()):
            s = self.sup[sid]
            po = self.next_id('PO', 5)
            expected = next_workday(d + timedelta(days=s['LeadTimeDays']))
            late = 0 if rng.random() < s['_rel'] else rng.choice((1, 2, 3, 5, 8))
            actual = next_workday(d + timedelta(days=s['LeadTimeDays'] + s['_bias'] + late - rng.choice((0, 0, 0, 1))))
            for n, (p, qty) in enumerate(lines, 1):
                line_id = f'{po}-{n}'
                self.tables['PurchaseOrders'].append(dict(POLineID=line_id, POID=po, SupplierID=sid, SKU=p['SKU'], WarehouseID=w, PODate=d,
                                                          ExpectedReceiptDate=expected, OrderedQuantity=qty, UnitCost=p['UnitCost'], Currency=CURRENCY))
                self.on_order[(w, p['SKU'])] += qty
                if actual <= END:
                    self.arrivals[actual].append((line_id, w, p, qty, s))

    # ── приёмка ──
    def receive(self, d, tasks):
        for line_id, w, p, qty, s in self.arrivals.pop(d, []):
            received = qty if rng.random() > 0.06 else int(qty * rng.uniform(0.7, 0.95))
            arrival = at(d, 7, 30) + timedelta(minutes=rng.randint(0, 270))
            unload_end = arrival + timedelta(minutes=rng.randint(5, 25))
            rejected = 0
            if rng.random() < s['_reject'] * 4:
                rejected = max(1, int(received * rng.uniform(0.02, 0.2)))
            accepted = received - rejected
            receipt = self.next_id('REC')
            row = dict(ReceiptID=receipt, POLineID=line_id, SKU=p['SKU'], WarehouseID=w, ArrivalTime=arrival, UnloadEndTime=unload_end,
                       PutawayStartTime=None, PutawayEndTime=None, ReceivedQuantity=received)
            self.tables['Receipts'].append(row)
            self.tables['InboundInspections'].append(dict(InspectionID=self.next_id('IIN'), ReceiptID=receipt, InspectedQuantity=received,
                                                          AcceptedQuantity=accepted, RejectReason=rng.choice(REJECT_REASONS) if rejected else ''))
            price = p['UnitCost'] if rng.random() > 0.08 else money(p['UnitCost'] * Decimal(rng.uniform(1.02, 1.07)))
            self.tables['SupplierInvoices'].append(dict(InvoiceLineID=self.next_id('SINV'), POLineID=line_id, InvoicedQuantity=received,
                                                        InvoicedUnitCost=price, Currency=CURRENCY))
            self.on_order[(w, p['SKU'])] -= qty
            tasks[w].append(dict(kind='putaway', release=unload_end + timedelta(minutes=rng.choice((0, 5, 10, 20, 45, 90))), qty=accepted,
                                 sku=p['SKU'], ref=receipt, row=row, warehouse=w, accepted=accepted))

    # ── отгрузка ──
    def ship(self, d, tasks):
        for w in WAREHOUSES:
            bad_day = rng.random() < 0.06
            pending = sorted(self.open_lines[w], key=lambda l: (l['row']['PromisedShipDate'], l['row']['OrderLineID']))
            done = []
            for line in pending:
                row = line['row']
                if row['OrderDate'] >= d or d < row['PromisedShipDate'] - timedelta(days=1):
                    continue
                if bad_day and rng.random() < 0.3:
                    continue
                if rng.random() < 0.025:             # отдельные строки задерживаются по операционным причинам
                    continue
                key = (w, row['SKU'])
                qty = min(line['remaining'], self.onhand[key] - sum(t['qty'] for t in tasks[w] if t['kind'] == 'pick' and t['sku'] == row['SKU']))
                if qty <= 0:
                    continue
                tasks[w].append(dict(kind='pick', release=at(d, 8), qty=qty, sku=row['SKU'], line=line, warehouse=w))
                line['remaining'] -= qty
                if line['remaining'] == 0:
                    done.append(line)
            for line in done:
                self.open_lines[w].remove(line)

    # ── выполнение задач сотрудниками ──
    def work(self, d, tasks):
        for w in WAREHOUSES:
            # Бригада дня планируется по объёму заданий: примерно 6,5 часа учтённой работы на человека.
            planned = sum(12 + 0.15 * t['qty'] if t['kind'] == 'putaway' else 7 + 0.33 * t['qty'] for t in tasks[w])
            crew = min(15, max(1, math.ceil(planned / 390)))
            team = sorted(rng.sample([e for e in self.employees if e['_wh'] == w], crew), key=lambda e: e['EmployeeID'])
            free = {e['EmployeeID']: at(d, *SHIFT_START) for e in team}
            last_end = dict(free)
            shift_ids = {e['EmployeeID']: self.next_id('SH') for e in team}
            if not team:
                continue
            by_id = {e['EmployeeID']: e for e in team}

            def do(task_minutes, release, emp=None):
                emp = emp or min(free, key=lambda k: (max(free[k], release), k))
                start = max(free[emp], release)
                minutes = task_minutes / by_id[emp]['_speed'] * rng.uniform(0.75, 1.35)
                duration = timedelta(seconds=round(minutes * 60))
                lunch, lunch_end = at(d, 11, 30), at(d, 12, 0)          # неоплачиваемый перерыв 11:30–12:00
                if start < lunch_end and start + duration > lunch:
                    start = lunch_end
                end = start + duration
                free[emp] = end
                last_end[emp] = max(last_end[emp], end)
                return emp, start, end

            # Задания выполняются по мере появления: сначала то, что раньше стало доступно.
            for t in sorted(tasks[w], key=lambda t: (t['release'], t['kind'] != 'putaway')):
                if t['kind'] == 'putaway':
                    emp, start, end = do(12 + 0.15 * t['qty'], t['release'])
                    t['row']['PutawayStartTime'], t['row']['PutawayEndTime'] = start, end
                    self.onhand[(w, t['sku'])] += t['accepted']
                    self.week_in[(w, t['sku'])] += t['accepted']
                    self.tables['Operations'].append(dict(OperationID=self.next_id('OP', 7), OperationType='putaway', ReferenceID=t['ref'], SKU=t['sku'],
                                                          WarehouseID=w, EmployeeID=emp, ShiftID=shift_ids[emp], StartTime=start, EndTime=end, Quantity=t['accepted']))
                    continue
                line, row = t['line'], t['line']['row']
                shipment = self.next_id('SHP')
                emp, p_start, p_end = do(3 + 0.25 * t['qty'], t['release'])
                self.tables['Operations'].append(dict(OperationID=self.next_id('OP', 7), OperationType='pick', ReferenceID=shipment, SKU=row['SKU'],
                                                      WarehouseID=w, EmployeeID=emp, ShiftID=shift_ids[emp], StartTime=p_start, EndTime=p_end, Quantity=t['qty']))
                emp2, k_start, k_end = do(4 + 0.08 * t['qty'], p_end, emp)          # упаковывает тот же сотрудник, что собирал
                self.tables['Operations'].append(dict(OperationID=self.next_id('OP', 7), OperationType='pack', ReferenceID=shipment, SKU=row['SKU'],
                                                      WarehouseID=w, EmployeeID=emp2, ShiftID=shift_ids[emp2], StartTime=k_start, EndTime=k_end, Quantity=t['qty']))
                pickup = at(d, 16) if k_end <= at(d, 15, 45) else round_to(k_end + timedelta(minutes=30), 30)
                customer = line['customer']
                transit, base, per_km, per_kg, reliability = CARRIERS[customer['_carrier']]
                planned = pickup.date() + timedelta(days=transit)
                delay = 0 if rng.random() < reliability else rng.choice((1, 1, 2, 3))
                delivery = at(planned, rng.randint(9, 17)) + timedelta(days=delay)
                self.onhand[(w, row['SKU'])] -= t['qty']
                self.backlog[(w, row['SKU'])] -= t['qty']
                self.week_out[(w, row['SKU'])] += t['qty']
                line['shipped'] += t['qty']
                line['shipments'] += 1
                self.tables['Shipments'].append(dict(ShipmentID=shipment, OrderLineID=row['OrderLineID'], SKU=row['SKU'], WarehouseID=w, ShipDate=pickup,
                                                     DeliveryDate=delivery if delivery <= SNAPSHOT_END else None, CarrierPlannedDeliveryDate=planned,
                                                     ShippedQuantity=t['qty'], CarrierID=customer['_carrier']))
                weight = (self.prod[row['SKU']]['WeightKg'] * t['qty']).quantize(CENT)
                cost = money(base + per_km * customer['_km'] + per_kg * weight)
                self.tables['Freight'].append(dict(InvoiceLineID=self.next_id('FRT'), ShipmentID=shipment, CarrierID=customer['_carrier'],
                                                   DistanceKm=customer['_km'], WeightKg=weight, FreightCost=cost, Currency=CURRENCY))
                if rng.random() < 0.25:
                    defect = rng.random() < 0.06
                    self.tables['Quality'].append(dict(InspectionID=self.next_id('QC'), ShipmentID=shipment, SKU=row['SKU'], InspectionDate=k_end + timedelta(minutes=5),
                                                       InspectedQuantity=t['qty'], DefectiveQuantity=rng.randint(1, max(1, t['qty'] // 8)) if defect else 0,
                                                       ErrorCategory=rng.choices(ERRORS, ERROR_WEIGHTS)[0] if defect else 'none'))
                if delivery <= SNAPSHOT_END and rng.random() < 0.03:
                    rd = (delivery + timedelta(days=rng.randint(3, 28))).date()
                    if rd <= END:
                        self.tables['Returns'].append(dict(ReturnID=self.next_id('RET'), OrderLineID=row['OrderLineID'], SKU=row['SKU'], ReturnDate=rd,
                                                           ReturnedQuantity=rng.randint(1, t['qty']), ReturnReason=rng.choice(RETURN_REASONS)))
                if delivery <= SNAPSHOT_END and rng.random() < (0.08 if delay else 0.008):
                    cd = (delivery + timedelta(days=rng.randint(0, 10))).date()
                    if cd <= END:
                        category = 'late_delivery' if delay and rng.random() < 0.7 else rng.choice(COMPLAINT_CATEGORIES)
                        self.tables['Complaints'].append(dict(ComplaintID=self.next_id('CMP'), ComplaintDate=cd, CustomerID=customer['CustomerID'],
                                                              OrderID=row['OrderID'], Category=category))
            for e in team:
                eid = e['EmployeeID']
                end = max(at(d, *SHIFT_END), round_to(last_end[eid], 15))
                self.tables['Shifts'].append(dict(ShiftID=shift_ids[eid], EmployeeID=eid, WarehouseID=w, ShiftStart=at(d, *SHIFT_START),
                                                  ShiftEnd=end, BreakMinutes=BREAK_MIN, HourlyRate=e['HourlyRate'], Currency=CURRENCY))

    # ── еженедельные снимки остатков и инвентаризации ──
    def snapshot(self, d):
        for w in WAREHOUSES:
            for p in self.products:
                key = (w, p['SKU'])
                if d < p['LaunchDate'] - timedelta(days=28) and self.onhand[key] == 0:
                    continue
                self.tables['Stock'].append(dict(SnapshotID=self.next_id('ST', 7), SKU=p['SKU'], WarehouseID=w, LocationID=self.locations[key], Date=d,
                                                 OpeningQuantity=self.week_open[key], ReceivedQuantity=self.week_in[key], ShippedQuantity=self.week_out[key],
                                                 StockQuantity=self.onhand[key], UnitCost=p['UnitCost'], Currency=CURRENCY))
                self.week_open[key] = self.onhand[key]
        self.week_in.clear()
        self.week_out.clear()

    def cycle_count(self, d):
        for w in WAREHOUSES:
            candidates = [p for p in self.products if self.onhand[(w, p['SKU'])] > 0]
            for p in rng.sample(candidates, min(8, len(candidates))):
                system = self.onhand[(w, p['SKU'])]
                counted = system if rng.random() < 0.85 else max(0, system + rng.choice((-1, 1)) * max(1, int(system * rng.uniform(0.01, 0.06))))
                self.tables['CycleCounts'].append(dict(CountID=self.next_id('CNT'), SKU=p['SKU'], LocationID=self.locations[(w, p['SKU'])],
                                                       CountDate=d, SystemQuantity=system, CountedQuantity=counted, UnitCost=p['UnitCost'], Currency=CURRENCY))

    def forecasts(self, d):
        m = month_index(d)
        if m < 3:
            return
        for p in self.products:
            if d < p['LaunchDate']:
                continue
            history = [self.ordered_by_month[(p['SKU'], k)] for k in range(m - 3, m)]
            level = sum(history) / 3
            for h in range(3):
                target = date(d.year + (d.month - 1 + h) // 12, (d.month - 1 + h) % 12 + 1, 1)
                if target > END:
                    break
                value = max(0, round(level * rng.uniform(0.85, 1.15)))
                self.tables['Forecasts'].append(dict(SKU=p['SKU'], ForecastDate=d, TargetPeriod=target, ForecastQuantity=value))

    def costs(self, month_start):
        for w in WAREHOUSES:
            factor = Decimal('1') if w == 'WH01' else Decimal('0.7')
            for cost_type, base in COST_TYPES.items():
                budget = money(base * factor)
                seasonal = Decimal(str(1 + (0.25 if cost_type == 'energy' and month_start.month in (11, 12, 1, 2) else 0)))
                actual = money(budget * seasonal * Decimal(str(rng.uniform(0.94, 1.08))))
                period = month_start.isoformat()
                self.tables['WarehouseCosts'].append(dict(Period=period, WarehouseID=w, CostType=cost_type, Amount=actual, Currency=CURRENCY))
                self.tables['Budgets'].append(dict(Period=period, WarehouseID=w, CostType=cost_type, BudgetAmount=budget, Currency=CURRENCY))

    # ── основной цикл ──
    def run(self):
        for d in days(START, END):
            if d.day == 1:
                self.costs(d)
            if is_workday(d):
                if month_index(d) not in self.forecasted:          # прогноз выпускается в первый рабочий день месяца
                    self.forecasted.add(month_index(d))
                    self.forecasts(d)
                if d.weekday() == 0:
                    self.replenish(d)
                tasks = {w: [] for w in WAREHOUSES}
                self.receive(d, tasks)
                self.ship(d, tasks)
                self.work(d, tasks)
                self.new_orders(d)
                if d.weekday() == 2:
                    self.cycle_count(d)
            else:
                self.arrivals.pop(d, None)       # в выходные поставки не приходят (дата прихода уже сдвинута на рабочий день)
            if d.weekday() == 6 or d == END:
                self.snapshot(d)
        self.finish()

    def finish(self):
        shipped = defaultdict(int)
        for s in self.tables['Shipments']:
            shipped[s['OrderLineID']] += s['ShippedQuantity']
        for row in self.tables['Orders']:
            if row['Status'] == 'Cancelled':
                continue
            q = shipped[row['OrderLineID']]
            row['Status'] = 'Shipped' if q >= row['OrderedQuantity'] else 'Partially shipped' if q else 'Open'
        for p in self.products:
            first = month_index(max(p['LaunchDate'], START))
            for m in range(first, month_index(END) + 1):
                y, mo = START.year + (START.month - 1 + m) // 12, (START.month - 1 + m) % 12 + 1
                qty = self.ordered_by_month[(p['SKU'], m)]
                self.tables['Demand'].append(dict(RecordID=None, SKU=p['SKU'], Date=date(y, mo, 1), DemandQuantity=qty,
                                                  LineValue=money(p['UnitCost'] * qty), Currency=CURRENCY, UnitOfMeasure=UOM))
        self.tables['Demand'].sort(key=lambda r: (r['Date'], r['SKU']))
        for i, r in enumerate(self.tables['Demand'], 1):
            r['RecordID'] = f'D{i:06d}'


COLUMNS = {
    'Demand': ('RecordID', 'SKU', 'Date', 'DemandQuantity', 'LineValue', 'Currency', 'UnitOfMeasure'),
    'Products': ('SKU', 'ProductName', 'Category', 'SupplierID', 'UnitCost', 'UnitPrice', 'UnitOfMeasure', 'WeightKg', 'LaunchDate', 'Currency'),
    'Suppliers': ('SupplierID', 'SupplierName', 'LeadTimeDays', 'Currency'),
    'Employees': ('EmployeeID', 'EmployeeName', 'HourlyRate', 'Currency'),
    'Customers': ('CustomerID', 'CarrierID', 'DistanceKm', 'WarehouseID'),
    'Locations': ('LocationID', 'WarehouseID', 'Zone', 'Capacity', 'CapacityUnit'),
    'Orders': ('OrderLineID', 'OrderID', 'CustomerID', 'SKU', 'WarehouseID', 'OrderDate', 'PromisedShipDate', 'PromisedDeliveryDate',
               'OrderedQuantity', 'UnitPrice', 'Currency', 'Status', 'CancellationReason'),
    'Shipments': ('ShipmentID', 'OrderLineID', 'SKU', 'WarehouseID', 'ShipDate', 'DeliveryDate', 'CarrierPlannedDeliveryDate', 'ShippedQuantity', 'CarrierID'),
    'PurchaseOrders': ('POLineID', 'POID', 'SupplierID', 'SKU', 'WarehouseID', 'PODate', 'ExpectedReceiptDate', 'OrderedQuantity', 'UnitCost', 'Currency'),
    'Receipts': ('ReceiptID', 'POLineID', 'SKU', 'WarehouseID', 'ArrivalTime', 'UnloadEndTime', 'PutawayStartTime', 'PutawayEndTime', 'ReceivedQuantity'),
    'InboundInspections': ('InspectionID', 'ReceiptID', 'InspectedQuantity', 'AcceptedQuantity', 'RejectReason'),
    'SupplierInvoices': ('InvoiceLineID', 'POLineID', 'InvoicedQuantity', 'InvoicedUnitCost', 'Currency'),
    'Operations': ('OperationID', 'OperationType', 'ReferenceID', 'SKU', 'WarehouseID', 'EmployeeID', 'ShiftID', 'StartTime', 'EndTime', 'Quantity'),
    'Shifts': ('ShiftID', 'EmployeeID', 'WarehouseID', 'ShiftStart', 'ShiftEnd', 'BreakMinutes', 'HourlyRate', 'Currency'),
    'Stock': ('SnapshotID', 'SKU', 'WarehouseID', 'LocationID', 'Date', 'OpeningQuantity', 'ReceivedQuantity', 'ShippedQuantity', 'StockQuantity', 'UnitCost', 'Currency'),
    'CycleCounts': ('CountID', 'SKU', 'LocationID', 'CountDate', 'SystemQuantity', 'CountedQuantity', 'UnitCost', 'Currency'),
    'Quality': ('InspectionID', 'ShipmentID', 'SKU', 'InspectionDate', 'InspectedQuantity', 'DefectiveQuantity', 'ErrorCategory'),
    'Freight': ('InvoiceLineID', 'ShipmentID', 'CarrierID', 'DistanceKm', 'WeightKg', 'FreightCost', 'Currency'),
    'Forecasts': ('SKU', 'ForecastDate', 'TargetPeriod', 'ForecastQuantity'),
    'Returns': ('ReturnID', 'OrderLineID', 'SKU', 'ReturnDate', 'ReturnedQuantity', 'ReturnReason'),
    'Complaints': ('ComplaintID', 'ComplaintDate', 'CustomerID', 'OrderID', 'Category'),
    'WarehouseCosts': ('Period', 'WarehouseID', 'CostType', 'Amount', 'Currency'),
    'Budgets': ('Period', 'WarehouseID', 'CostType', 'BudgetAmount', 'Currency'),
}


def write(sim, out):
    out.mkdir(parents=True, exist_ok=True)
    sim.tables['Products'] = [{k: v for k, v in p.items() if not k.startswith('_')} for p in sim.products]
    sim.tables['Suppliers'] = [{k: v for k, v in s.items() if not k.startswith('_')} for s in sim.suppliers]
    sim.tables['Employees'] = [{k: v for k, v in e.items() if not k.startswith('_')} for e in sim.employees]
    sim.tables['Customers'] = [dict(CustomerID=c['CustomerID'], CarrierID=c['_carrier'], DistanceKm=c['_km'], WarehouseID=c['_wh']) for c in sim.customers]
    for name, columns in COLUMNS.items():
        with open(out / f'{name}.csv', 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f, delimiter=';', lineterminator='\n')
            writer.writerow(columns)
            for row in sim.tables[name]:
                writer.writerow(['' if row.get(c) is None else iso(row[c]) if isinstance(row[c], (date, datetime)) else row[c] for c in columns])
    return {name: len(sim.tables[name]) for name in COLUMNS}


if __name__ == '__main__':
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / 'out'
    sim = Sim()
    sim.run()
    counts = write(sim, target / 'csv')
    for name, n in counts.items():
        print(f'{name:20} {n:7d}')
