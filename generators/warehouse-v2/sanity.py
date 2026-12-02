"""Проверки целостности и правдоподобия учебного набора v2. Читает только CSV, код приложения не импортирует.

Запуск: python sanity.py [папка с csv]
Код возврата 1, если нарушено хоть одно обязательное правило.
"""
import csv
import statistics
import sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path

folder = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / 'out' / 'csv'
T = {p.stem: list(csv.DictReader(open(p, encoding='utf-8'), delimiter=';')) for p in sorted(folder.glob('*.csv'))}
errors, info = [], []


def must(condition, text):
    (info if condition else errors).append(('OK   ' if condition else 'FAIL ') + text)


def dt(s):
    return datetime.fromisoformat(s)


KEYS = {'Demand': ('RecordID',), 'Products': ('SKU',), 'Suppliers': ('SupplierID',), 'Employees': ('EmployeeID',), 'Customers': ('CustomerID',),
        'Locations': ('LocationID',), 'Orders': ('OrderLineID',), 'Shipments': ('ShipmentID',), 'PurchaseOrders': ('POLineID',),
        'Receipts': ('ReceiptID',), 'InboundInspections': ('InspectionID',), 'SupplierInvoices': ('InvoiceLineID',), 'Operations': ('OperationID',),
        'Shifts': ('ShiftID',), 'Stock': ('SnapshotID',), 'CycleCounts': ('CountID',), 'Quality': ('InspectionID',), 'Freight': ('InvoiceLineID',),
        'Forecasts': ('SKU', 'ForecastDate', 'TargetPeriod'), 'Returns': ('ReturnID',), 'Complaints': ('ComplaintID',),
        'WarehouseCosts': ('Period', 'WarehouseID', 'CostType'), 'Budgets': ('Period', 'WarehouseID', 'CostType')}
for name, key in KEYS.items():
    values = [tuple(r[k] for k in key) for r in T[name]]
    must(len(values) == len(set(values)) and all(all(v) for v in values), f'{name}: ключ {"+".join(key)} уникален и заполнен ({len(values)} строк)')
    must(len(values) <= 100000, f'{name}: не больше 100 000 строк (лимит программы)')

LINKS = [('Demand', 'SKU', 'Products', 'SKU'), ('Orders', 'SKU', 'Products', 'SKU'), ('Orders', 'CustomerID', 'Customers', 'CustomerID'),
         ('Shipments', 'OrderLineID', 'Orders', 'OrderLineID'), ('PurchaseOrders', 'SupplierID', 'Suppliers', 'SupplierID'),
         ('Receipts', 'POLineID', 'PurchaseOrders', 'POLineID'), ('InboundInspections', 'ReceiptID', 'Receipts', 'ReceiptID'),
         ('SupplierInvoices', 'POLineID', 'PurchaseOrders', 'POLineID'), ('Operations', 'ShiftID', 'Shifts', 'ShiftID'),
         ('Shifts', 'EmployeeID', 'Employees', 'EmployeeID'), ('Quality', 'ShipmentID', 'Shipments', 'ShipmentID'),
         ('Freight', 'ShipmentID', 'Shipments', 'ShipmentID'), ('Returns', 'OrderLineID', 'Orders', 'OrderLineID'),
         ('Complaints', 'OrderID', 'Orders', 'OrderID'), ('Stock', 'LocationID', 'Locations', 'LocationID'),
         ('CycleCounts', 'LocationID', 'Locations', 'LocationID'), ('Forecasts', 'SKU', 'Products', 'SKU'), ('Products', 'SupplierID', 'Suppliers', 'SupplierID')]
for left, lk, right, rk in LINKS:
    target = {r[rk] for r in T[right]}
    missing = sum(1 for r in T[left] if r[lk] not in target)
    must(missing == 0, f'Связь {left}.{lk} → {right}.{rk}: без пары {missing}')
refs = {r['ShipmentID'] for r in T['Shipments']} | {r['ReceiptID'] for r in T['Receipts']}
must(all(r['ReferenceID'] in refs for r in T['Operations']), 'Operations.ReferenceID ссылается на отгрузку или приёмку')

# Балансы остатков по неделям: начальный + приход − расход = конечный; остаток не отрицательный
bad = [r['SnapshotID'] for r in T['Stock'] if int(r['OpeningQuantity']) + int(r['ReceivedQuantity']) - int(r['ShippedQuantity']) != int(r['StockQuantity'])]
must(not bad, f'Stock: баланс недели сходится во всех строках (ошибок {len(bad)})')
must(all(int(r['StockQuantity']) >= 0 for r in T['Stock']), 'Stock: нет отрицательных остатков')
chain = defaultdict(list)
for r in T['Stock']:
    chain[(r['WarehouseID'], r['SKU'])].append(r)
broken = sum(1 for rows in chain.values() for a, b in zip(rows, rows[1:]) if a['StockQuantity'] != b['OpeningQuantity'])
must(broken == 0, f'Stock: конечный остаток недели = начальный следующей ({broken} разрывов)')
shipped_total = sum(int(r['ShippedQuantity']) for r in T['Shipments'])
must(shipped_total == sum(int(r['ShippedQuantity']) for r in T['Stock']), f'Отгрузки = расход в снимках остатков ({shipped_total} шт.)')
accepted = sum(int(r['AcceptedQuantity']) for r in T['InboundInspections'])
must(accepted == sum(int(r['ReceivedQuantity']) for r in T['Stock']), f'Принято при контроле = приход в снимках ({accepted} шт.)')

# Заказы и отгрузки
shipped = Counter()
for s in T['Shipments']:
    shipped[s['OrderLineID']] += int(s['ShippedQuantity'])
orders = {o['OrderLineID']: o for o in T['Orders']}
must(all(shipped[k] <= int(o['OrderedQuantity']) for k, o in orders.items()), 'Отгружено по строке не больше заказанного')
must(all(shipped[k] == 0 for k, o in orders.items() if o['Status'] == 'Cancelled'), 'Отменённые строки не отгружались')
statuses = Counter(o['Status'] for o in T['Orders'])
info.append(f'INFO Статусы строк заказов: {dict(statuses)}')
lines_multi = Counter(Counter(s['OrderLineID'] for s in T['Shipments']).values())
info.append(f'INFO Строк с 1, 2, 3… отгрузками: {dict(sorted(lines_multi.items()))}')
order_sizes = Counter(Counter(o['OrderID'] for o in T['Orders']).values())
info.append(f'INFO Заказов с 1, 2, 3, 4 строками: {dict(sorted(order_sizes.items()))}')
on_time_ship = [dt(s['ShipDate']).date() <= date.fromisoformat(orders[s['OrderLineID']]['PromisedShipDate']) for s in T['Shipments']]
info.append(f'INFO Отгрузок не позже обещанной даты: {sum(on_time_ship) / len(on_time_ship):.1%}')
carrier_ok = [dt(s['DeliveryDate']).date() <= date.fromisoformat(s['CarrierPlannedDeliveryDate']) for s in T['Shipments'] if s['DeliveryDate']]
info.append(f'INFO Доставок перевозчиком в плановый день: {sum(carrier_ok) / len(carrier_ok):.1%}')
must(all(dt(s['ShipDate']).date() > date.fromisoformat(orders[s['OrderLineID']]['OrderDate']) for s in T['Shipments']), 'Отгрузка позже даты заказа')
must(all(not s['DeliveryDate'] or dt(s['DeliveryDate']) > dt(s['ShipDate']) for s in T['Shipments']), 'Доставка позже отгрузки')

# Приёмка
must(all(dt(r['ArrivalTime']) < dt(r['UnloadEndTime']) <= dt(r['PutawayStartTime']) < dt(r['PutawayEndTime']) for r in T['Receipts']),
     'Приёмка: прибытие < конец разгрузки ≤ начало размещения < конец размещения')
po = {p['POLineID']: p for p in T['PurchaseOrders']}
late = [dt(r['ArrivalTime']).date() > date.fromisoformat(po[r['POLineID']]['ExpectedReceiptDate']) for r in T['Receipts']]
info.append(f'INFO Поставок позже ожидаемой даты: {sum(late) / len(late):.1%}')
short = sum(1 for r in T['Receipts'] if int(r['ReceivedQuantity']) < int(po[r['POLineID']]['OrderedQuantity']))
info.append(f'INFO Поставок с недовложением: {short} из {len(T["Receipts"])}')

# Операции и смены
shifts = {s['ShiftID']: s for s in T['Shifts']}
outside = sum(1 for o in T['Operations'] if not (dt(shifts[o['ShiftID']]['ShiftStart']) <= dt(o['StartTime']) < dt(o['EndTime']) <= dt(shifts[o['ShiftID']]['ShiftEnd'])))
must(outside == 0, f'Операции внутри своей смены ({outside} нарушений)')
must(all(o['EmployeeID'] == shifts[o['ShiftID']]['EmployeeID'] for o in T['Operations']), 'Сотрудник операции = сотрудник смены')
by_emp = defaultdict(list)
for o in T['Operations']:
    by_emp[o['EmployeeID']].append((dt(o['StartTime']), dt(o['EndTime'])))
overlaps = sum(1 for spans in by_emp.values() for a, b in zip(sorted(spans), sorted(spans)[1:]) if b[0] < a[1])
must(overlaps == 0, f'Операции одного сотрудника не пересекаются ({overlaps})')
lunch = sum(1 for o in T['Operations'] if dt(o['StartTime']).time() < datetime(2000, 1, 1, 12).time() and dt(o['EndTime']).time() > datetime(2000, 1, 1, 11, 30).time()
            and dt(o['StartTime']).date() == dt(o['EndTime']).date())
must(lunch == 0, f'Операции не заходят на обед 11:30–12:00 ({lunch})')
paid = [(dt(s['ShiftEnd']) - dt(s['ShiftStart'])).total_seconds() / 3600 - int(s['BreakMinutes']) / 60 for s in T['Shifts']]
over = [h for h in paid if h > 8]
info.append(f'INFO Смен с переработкой: {len(over)} из {len(paid)} ({len(over) / len(paid):.1%}); максимум {max(paid):.2f} ч')
work = sum((dt(o['EndTime']) - dt(o['StartTime'])).total_seconds() for o in T['Operations']) / 3600
info.append(f'INFO Использование рабочего времени: {work / sum(paid):.1%}')
durations = Counter(o['OperationType'] for o in T['Operations'])
info.append(f'INFO Операций по типам: {dict(durations)}')
pick_minutes = [(dt(o['EndTime']) - dt(o['StartTime'])).total_seconds() / 60 for o in T['Operations'] if o['OperationType'] == 'pick']
info.append(f'INFO Отбор, минут: медиана {statistics.median(pick_minutes):.1f}, разброс {min(pick_minutes):.1f}–{max(pick_minutes):.1f}')

# Остатки: дефицит, вместимость
zero_weeks = sum(1 for r in T['Stock'] if r['StockQuantity'] == '0')
info.append(f'INFO Недельных снимков с нулевым остатком: {zero_weeks} из {len(T["Stock"])}')
capacity = {l['LocationID']: int(l['Capacity']) for l in T['Locations']}
last = {}
for r in T['Stock']:
    last[r['LocationID']] = r
over_cap = sum(1 for loc, r in last.items() if int(r['StockQuantity']) > capacity[loc])
info.append(f'INFO Мест хранения переполнено на дату среза: {over_cap} из {len(last)}')

# Ловушки XYZ
demand = defaultdict(list)
for r in T['Demand']:
    demand[r['SKU']].append(int(r['DemandQuantity']))
for sku, pair in {'SKU0901': (30, 10), 'SKU0902': (31, 10), 'SKU0903': (20, 0), 'SKU0904': (21, 0), 'SKU0905': (40, 39), 'SKU0906': (60, 0)}.items():
    series = demand[sku]
    must(series == [pair[k % 2] for k in range(24)], f'Ловушка {sku}: 24 месяца ряда {pair}')
counts = Counter(r['CountedQuantity'] == r['SystemQuantity'] for r in T['CycleCounts'])
info.append(f'INFO Инвентаризаций без расхождения: {counts[True]} из {sum(counts.values())}')
defects = Counter(q['ErrorCategory'] for q in T['Quality'])
info.append(f'INFO Категории контроля: {dict(defects)}')

print('\n'.join(info + errors))
print(f'\nНарушений: {len(errors)}')
sys.exit(1 if errors else 0)
