# LOQMETRA — открытые учебные данные и каталог методов

**English summary below.**

Синтетические (полностью выдуманные) складские данные и описание аналитических методов для склада, запасов и логистики. Набор сделан при разработке программы **LOQMETRA Analytics** — локального приложения для Windows, которое считает ABC/XYZ, OTIF, оборачиваемость и другие показатели из Excel/CSV: <https://loqmetra.com>.

Код программы здесь **не публикуется**: в репозитории только данные, описания и генератор учебного склада.

## Что внутри

| Папка | Что это |
|---|---|
| `docs/METHOD-CATALOG.md` | Каталог 51 метода: назначение, нужные поля, формула, допущения и ограничения |
| `docs/DATA-DICTIONARY.md` | Словарь данных (сокращённый): таблицы, поля, типы, примеры названий столбцов |
| `data/demo/` | Маленький демонстрационный набор: спрос, остатки, товары, затраты |
| `data/abc-xyz/` | 200 SKU × 24 месяца спроса и **готовый ответ** ABC / XYZ / ABC–XYZ — для самопроверки |
| `data/otif-nordpeak/` | Кейс OTIF: вымышленная компания NordPeak Outdoor, 2 268 строк заказов, правила «вовремя» и «полностью» на листе README |
| `challenges/dommelvaart/` | Задача без ответа: выгрузка вымышленного дистрибьютора запчастей Dommelvaart Techniek (ERP «NOVAX 4», названия столбцов по-нидерландски). В данных есть «ловушки», какие — не сказано |
| `generators/warehouse-v2/` | Генератор целого учебного склада (заказы, отгрузки, закупки, приёмка, инвентаризации, смены, затраты — 23 таблицы) и проверка его целостности |

## Параметры эталона ABC/XYZ (`data/abc-xyz/`)

- ABC по стоимости строк (`LineValue`) за весь период: A — до 80 % накопленной доли, B — до 95 %, C — остальное.
- XYZ по месячному спросу: коэффициент вариации CV = стандартное отклонение (по генеральной совокупности) / среднее; X — CV ≤ 0,5, Y — CV ≤ 1,0, Z — больше.
- Пропущенный месяц не считается нулём.

Если ваш расчёт в Excel, Python или другой программе дал другой результат, напишите в **Discussions**: разберём, где расходится.

## Как запустить генератор склада

Нужен Python 3 (проверено на 3.13), только стандартная библиотека.

```
cd generators/warehouse-v2
python generate.py            # создаёт папку out/csv (≈ 18 МБ, одинаковая при каждом запуске)
python sanity.py              # проверка целостности; «Нарушений: 0» — всё в порядке
```

## Обратная связь

Нашли ошибку в эталоне, непонятную формулу или хотите набор под другую задачу — откройте обсуждение во вкладке **Discussions** или **Issues**.

## Лицензия

Данные и документы — **CC BY 4.0**, код генераторов — **MIT** (подробно в `LICENSE`). Все компании, люди и цифры вымышлены. Проект не связан ни с одним работодателем и ни с одной упомянутой в данных маркой.

---

## English summary

Open, fully synthetic warehouse / inventory / logistics datasets and a catalogue of 51 analytics methods, created while building **LOQMETRA Analytics**, a local Windows app for supply-chain analytics (<https://loqmetra.com>). The app's source code is not published here.

- `docs/` — method catalogue (purpose, required fields, formula, assumptions, limits) and a shortened data dictionary (in Russian).
- `data/abc-xyz/` — 200 SKUs × 24 months with the expected ABC / XYZ / ABC–XYZ answer (A ≤ 80 %, B ≤ 95 % cumulative value; X: CV ≤ 0.5, Y: CV ≤ 1.0, population SD; a missing month is not treated as zero).
- `data/otif-nordpeak/` — OTIF case study (fictional NordPeak Outdoor), rules on the README sheet.
- `challenges/dommelvaart/` — an export from a fictional spare-parts distributor with hidden data traps; no answer key.
- `generators/warehouse-v2/` — deterministic generator of a complete synthetic warehouse (23 tables), plus an integrity check.

Feedback is welcome in **Discussions** and **Issues**. Data and docs: CC BY 4.0; code: MIT. All companies, people and numbers are fictional.
