# Словарь данных LOQMETRA

Сокращённая версия: у каждого поля показаны только первые 3 синонима из полного списка программы.

Сопоставление по названию — только предложение. Неоднозначные названия (Quantity, Value, Amount, Date при нескольких датах) назначаются пользователем вручную.

## Спрос и стоимость по SKU (`demand`)

Одна строка: SKU × период (или строка продажи). Ключ: RecordID.

| Поле | Название | Тип | Синонимы | Нужно методам |
|---|---|---|---|---|
| RecordID | Номер записи | идентификатор | lineid, linenumber, regelnummer … | — |
| SKU | Артикул (SKU) | идентификатор | article, artikelnummer, artikel … | INV-ABC, INV-XYZ, INV-ABCXYZ, INV-FSN, INV-TURNOVER, INV-ROP, DEM-HISTORY, DEM-SEASON, DEM-FORECAST, DEM-ACCURACY |
| WarehouseID | Склад | идентификатор | warehouse, magazijn, site … | DEM-ACCURACY |
| Date | Дата записи / снимка | дата | datum, дата, transactiondate … | INV-ABC, INV-XYZ, INV-ABCXYZ, INV-FSN, INV-TURNOVER, INV-ROP, DEM-HISTORY, DEM-SEASON, DEM-FORECAST, DEM-ACCURACY |
| DemandQuantity | Подтверждённый спрос | количество | demand, vraag, спрос … | INV-ABC, INV-XYZ, INV-ABCXYZ, INV-FSN, INV-TURNOVER, INV-ROP, DEM-HISTORY, DEM-SEASON, DEM-FORECAST, DEM-ACCURACY |
| LineValue | Стоимость строки за период | деньги | lineamount, regelwaarde, стоимостьстроки … | INV-ABC, INV-XYZ, INV-ABCXYZ |
| UnitPrice | Цена продажи единицы | деньги | salesprice, price, verkoopprijs … | — |
| Currency | Валюта | валюта | wahrg, valuta, валюта … | INV-ABC, INV-XYZ, INV-ABCXYZ |
| UnitOfMeasure | Единица измерения | единица | uom, eenheid, единицаизмерения … | INV-ABC, INV-XYZ, INV-ABCXYZ, INV-FSN, INV-ROP, DEM-HISTORY, DEM-SEASON, DEM-FORECAST, DEM-ACCURACY |
| StockQuantity | Остаток | количество | stock, onhand, qtyonhand … | — |
| ItemType | Вид позиции (может быть пустым) | категория | linetype, typpolozky, tipodeartigo … | — |
| PriceUnit | Единица цены (цена указана за N единиц) (может быть пустым) | число | pricingunit, priceper, pricequantity … | — |

## Снимки остатков (`stock`)

Одна строка: Остаток SKU на дату среза (сколько лежит на складе). Ключ: SKU, WarehouseID, Date.

| Поле | Название | Тип | Синонимы | Нужно методам |
|---|---|---|---|---|
| SnapshotID | Номер снимка остатка | идентификатор |  | — |
| SKU | Артикул (SKU) | идентификатор | article, artikelnummer, artikel … | INV-OVERVIEW, INV-FSN, INV-MOVEMENT, INV-TURNOVER, INV-STOCKOUT, INV-AGING, INV-ABC-STOCK, INV-EXPIRY, INV-RECEIPT-AGE, WH-CAPACITY, COST-HOLDING |
| WarehouseID | Склад | идентификатор | warehouse, magazijn, site … | INV-OVERVIEW, INV-FSN, INV-MOVEMENT, INV-TURNOVER, INV-STOCKOUT, INV-AGING, INV-ABC-STOCK, WH-CAPACITY, COST-HOLDING |
| LocationID | Место хранения | идентификатор | location, bin, locatie … | INV-OVERVIEW, WH-CAPACITY |
| Date | Дата записи / снимка | дата | datum, дата, transactiondate … | INV-OVERVIEW, INV-FSN, INV-MOVEMENT, INV-TURNOVER, INV-STOCKOUT, INV-AGING, INV-ABC-STOCK, INV-EXPIRY, INV-RECEIPT-AGE, WH-CAPACITY, COST-HOLDING |
| OpeningQuantity | Начальный остаток периода | количество | openingstock, beginvoorraad, начальныиостаток … | INV-MOVEMENT |
| ReceivedQuantity | Получено | количество | received, receivedqty, ontvangen … | INV-MOVEMENT |
| ShippedQuantity | Отгружено | количество | shipped, shippedqty, verzonden … | INV-FSN, INV-MOVEMENT, INV-TURNOVER |
| StockQuantity | Остаток | количество | stock, onhand, qtyonhand … | INV-OVERVIEW, INV-FSN, INV-MOVEMENT, INV-TURNOVER, INV-STOCKOUT, INV-AGING, INV-ABC-STOCK, INV-EXPIRY, INV-RECEIPT-AGE, WH-CAPACITY, COST-HOLDING |
| UnitCost | Себестоимость единицы | деньги | costprice, costperunit, purchasecost … | INV-OVERVIEW, INV-TURNOVER, INV-AGING, INV-ABC-STOCK, INV-EXPIRY, INV-RECEIPT-AGE, COST-HOLDING |
| ProductName | Название товара (может быть пустым) | текст | description, itemname, partname … | INV-OVERVIEW, INV-ABC-STOCK, INV-EXPIRY, INV-RECEIPT-AGE |
| Category | Категория (может быть пустым) | категория | productcategory, categorie, категория … | INV-OVERVIEW |
| Brand | Бренд (может быть пустым) | текст | merk, бренд, торговаямарка … | INV-OVERVIEW |
| SupplierID | Поставщик | идентификатор | supplier, vendor, suppliercode … | INV-OVERVIEW |
| UnitOfMeasure | Единица измерения | единица | uom, eenheid, единицаизмерения … | — |
| StockValue | Стоимость остатка в файле (может быть пустым) | деньги | inventoryvalue, totalvalue, extendedvalue … | INV-OVERVIEW |
| ReorderPoint | Точка заказа в файле (может быть пустым) | количество | reorderlevel, rop, minlevel … | INV-OVERVIEW |
| LastReceiptDate | Дата последнего поступления (может быть пустым) | дата | lastreceipt, lastreceived, lastdelivery … | INV-RECEIPT-AGE |
| StatedABC | ABC-класс в файле (может быть пустым) | категория | abcclass, abc, abccategory … | INV-ABC-STOCK |
| ExpiryDate | Срок годности (может быть пустым) | дата | expiry, expiration, expirationdate … | INV-EXPIRY |
| LotNumber | Партия (может быть пустым) | текст | lot, batch, batchnumber … | INV-EXPIRY |
| Currency | Валюта | валюта | wahrg, valuta, валюта … | — |
| PriceUnit | Единица цены (цена указана за N единиц) (может быть пустым) | число | pricingunit, priceper, pricequantity … | — |

## Журнал движений (`movements`)

Одна строка: Одна проводка движения запаса (документ материала SAP, MB51). Ключ: MaterialDocument.

| Поле | Название | Тип | Синонимы | Нужно методам |
|---|---|---|---|---|
| MaterialDocument | Документ материала | идентификатор | mblnr, matdoc, documentarticle … | — |
| DocumentYear | Год документа (может быть пустым) | текст | mjahr, matdocyear, gjahr … | — |
| LineNumber | Номер строки в заказе | идентификатор | orderitemid, lineno, linenr … | — |
| SKU | Артикул (SKU) | идентификатор | article, artikelnummer, artikel … | — |
| WarehouseID | Склад | идентификатор | warehouse, magazijn, site … | — |
| LocationID | Место хранения | идентификатор | location, bin, locatie … | — |
| LotNumber | Партия (может быть пустым) | текст | lot, batch, batchnumber … | — |
| MovementType | Вид движения | категория | bwart, mvttype, typedemouvement … | — |
| Direction | Направление движения (может быть пустым) | категория | sentido, smer, richtung … | — |
| Date | Дата записи / снимка | дата | datum, дата, transactiondate … | — |
| Quantity | Количество операции | количество | taskqty, operationqty, aantal … | — |
| UnitOfMeasure | Единица измерения | единица | uom, eenheid, единицаизмерения … | — |
| LineValue | Стоимость строки за период | деньги | lineamount, regelwaarde, стоимостьстроки … | — |
| Currency | Валюта | валюта | wahrg, valuta, валюта … | — |
| POID | Номер закупочного заказа | идентификатор | purchaseorder, ponumber, inkooporder … | — |
| POItem | Позиция закупки (может быть пустым) | текст | ebelppo, itemofpo, postecommandeachat … | — |
| ShipmentID | Номер отгрузки | идентификатор | shipment, deliverynumber, zending … | — |
| CustomerID | Клиент (может быть пустым) | идентификатор | customer, client, klant … | — |
| SupplierID | Поставщик | идентификатор | supplier, vendor, suppliercode … | — |
| ReversedDocument | Сторнированный документ (может быть пустым) | идентификатор | smbln, reversedmatdoc, referencedocument … | — |

## Пересчёт единиц (`unit_conversions`)

Одна строка: Одна альтернативная единица товара (коробка, паллета) и её размер. Ключ: SKU, UnitOfMeasure.

| Поле | Название | Тип | Синонимы | Нужно методам |
|---|---|---|---|---|
| SKU | Артикул (SKU) | идентификатор | article, artikelnummer, artikel … | — |
| UnitOfMeasure | Единица измерения | единица | uom, eenheid, единицаизмерения … | — |
| ConversionNumerator | Базовых единиц в альтернативной (числитель) | число | umrez, numerator, counter … | — |
| ConversionDenominator | Альтернативных единиц (знаменатель) | число | umren, denominator, denominateur … | — |
| UnitsType | Тип единиц товара (может быть пустым) | категория | unittype, typjednotek, tipodeunidades | — |

## Инвентаризации (`cycle_counts`)

Одна строка: Один пересчёт SKU: учётный остаток и посчитанный. Ключ: CountID.

| Поле | Название | Тип | Синонимы | Нужно методам |
|---|---|---|---|---|
| CountID | Номер подсчёта | идентификатор | tellingid, iblnr, physicalinventorydocument … | INV-ACCURACY |
| LineNumber | Номер строки в заказе | идентификатор | orderitemid, lineno, linenr … | — |
| SKU | Артикул (SKU) | идентификатор | article, artikelnummer, artikel … | INV-ACCURACY |
| LocationID | Место хранения | идентификатор | location, bin, locatie … | INV-ACCURACY |
| LotNumber | Партия (может быть пустым) | текст | lot, batch, batchnumber … | — |
| CountDate | Дата подсчёта | дата | telldatum, датаинвентаризации, teldatum … | INV-ACCURACY |
| SystemQuantity | Учётный остаток | количество | systemqty, bookqty, systeemvoorraad … | INV-ACCURACY |
| CountedQuantity | Посчитано | количество | counted, countedqty, geteld … | INV-ACCURACY |
| UnitCost | Себестоимость единицы | деньги | costprice, costperunit, purchasecost … | INV-ACCURACY |
| UnitOfMeasure | Единица измерения | единица | uom, eenheid, единицаизмерения … | — |
| WarehouseID | Склад | идентификатор | warehouse, magazijn, site … | — |
| CountType | Вид пересчёта (может быть пустым) | категория | countkind, recountflag, telsoort … | INV-ACCURACY |
| PriceUnit | Единица цены (цена указана за N единиц) (может быть пустым) | число | pricingunit, priceper, pricequantity … | — |

## Справочник товаров (`products`)

Одна строка: Один SKU. Ключ: SKU.

| Поле | Название | Тип | Синонимы | Нужно методам |
|---|---|---|---|---|
| SKU | Артикул (SKU) | идентификатор | article, artikelnummer, artikel … | INV-ABC, INV-XYZ, INV-ROP, DEM-HISTORY, DEM-SEASON, DEM-FORECAST |
| ProductName | Название товара (может быть пустым) | текст | description, itemname, partname … | — |
| Category | Категория (может быть пустым) | категория | productcategory, categorie, категория … | — |
| SupplierID | Поставщик | идентификатор | supplier, vendor, suppliercode … | INV-ROP |
| LeadTimeDays | Заявленный срок поставки, дней | число | leadtime, levertijd, срокпоставки … | INV-ROP |
| UnitCost | Себестоимость единицы | деньги | costprice, costperunit, purchasecost … | INV-ABC |
| UnitPrice | Цена продажи единицы | деньги | salesprice, price, verkoopprijs … | — |
| UnitOfMeasure | Единица измерения | единица | uom, eenheid, единицаизмерения … | INV-ROP, DEM-HISTORY, DEM-SEASON, DEM-FORECAST |
| WeightKg | Вес, кг (может быть пустым) | число | weight, gewicht, вес … | — |
| LaunchDate | Дата начала продаж (может быть пустым) | дата | introductiedatum, датазапуска, anlagedatum … | INV-XYZ, INV-ROP |
| CasePack | Штук в коробке (может быть пустым) | число | packsize, unitspercase, qtypercase … | — |
| CasesPerPallet | Коробок на паллете (может быть пустым) | число | casespallet, csperpallet, cartonsperpallet … | — |
| Currency | Валюта | валюта | wahrg, valuta, валюта … | — |
| UnitsType | Тип единиц товара (может быть пустым) | категория | unittype, typjednotek, tipodeunidades | — |
| PriceUnit | Единица цены (цена указана за N единиц) (может быть пустым) | число | pricingunit, priceper, pricequantity … | — |

## Справочник поставщиков (`suppliers`)

Одна строка: Один поставщик. Ключ: SupplierID.

| Поле | Название | Тип | Синонимы | Нужно методам |
|---|---|---|---|---|
| SupplierID | Поставщик | идентификатор | supplier, vendor, suppliercode … | INV-ROP, SUP-LEADTIME |
| SupplierName | Название поставщика (может быть пустым) | текст | vendorname, leveranciersnaam, названиепоставщика … | — |
| LeadTimeDays | Заявленный срок поставки, дней | число | leadtime, levertijd, срокпоставки … | INV-ROP, SUP-LEADTIME |
| Currency | Валюта | валюта | wahrg, valuta, валюта … | — |

## Справочник сотрудников (`employees`)

Одна строка: Один сотрудник. Ключ: EmployeeID.

| Поле | Название | Тип | Синонимы | Нужно методам |
|---|---|---|---|---|
| EmployeeID | Сотрудник | идентификатор | employee, user, operator … | — |
| EmployeeName | Имя сотрудника (может быть пустым) | текст | name, naam, имя … | — |
| HourlyRate | Ставка в час | ставка | uurtarief, ставкавчас, stundenlohn … | — |
| Currency | Валюта | валюта | wahrg, valuta, валюта … | — |
| WeeklyHours | Часов в неделю по договору (может быть пустым) | число | contracthoursperweek, contractedhours, hoursperweek … | — |
| AltEmployeeID | Код сотрудника в WMS (может быть пустым) | идентификатор | wmscode, wmsid, codicewms … | — |
| WarehouseID | Склад | идентификатор | warehouse, magazijn, site … | — |

## Места хранения (`locations`)

Одна строка: Одно место хранения. Ключ: LocationID.

| Поле | Название | Тип | Синонимы | Нужно методам |
|---|---|---|---|---|
| LocationID | Место хранения | идентификатор | location, bin, locatie … | WH-CAPACITY |
| WarehouseID | Склад | идентификатор | warehouse, magazijn, site … | WH-CAPACITY |
| Zone | Зона склада (может быть пустым) | категория | area, зона, zona … | WH-CAPACITY |
| Capacity | Вместимость | число | maxcapacity, capaciteit, вместимость … | WH-CAPACITY |
| CapacityUnit | Единица вместимости (может быть пустым) | единица | единицавместимости | WH-CAPACITY |
| SKU | Артикул (SKU) | идентификатор | article, artikelnummer, artikel … | — |
| StockQuantity | Остаток | количество | stock, onhand, qtyonhand … | WH-CAPACITY |
| Date | Дата записи / снимка | дата | datum, дата, transactiondate … | WH-CAPACITY |
| UnitOfMeasure | Единица измерения | единица | uom, eenheid, единицаизмерения … | — |
| LotNumber | Партия (может быть пустым) | текст | lot, batch, batchnumber … | — |
| ExpiryDate | Срок годности (может быть пустым) | дата | expiry, expiration, expirationdate … | — |
| LastReceiptDate | Дата последнего поступления (может быть пустым) | дата | lastreceipt, lastreceived, lastdelivery … | — |

## Строки заказов клиентов (`orders`)

Одна строка: Одна строка заказа. Ключ: OrderLineID.

| Поле | Название | Тип | Синонимы | Нужно методам |
|---|---|---|---|---|
| OrderLineID | Строка заказа | идентификатор | orderline, orderregel, orderlinenumber … | WH-ONTIME-SHIP, ORD-VOLUME, ORD-CYCLE, ORD-BACKLOG, ORD-FILL, ORD-CANCEL, TR-CARRIER-OT, SVC-OTIF, SVC-COMPLAINTS, COST-HANDLING |
| OrderID | Номер заказа | идентификатор | ordernumber, ordernummer, order … | ORD-VOLUME, ORD-CYCLE, ORD-BACKLOG, ORD-FILL, ORD-CANCEL, SVC-OTIF, SVC-COMPLAINTS, COST-HANDLING |
| LineNumber | Номер строки в заказе | идентификатор | orderitemid, lineno, linenr … | — |
| CustomerID | Клиент (может быть пустым) | идентификатор | customer, client, klant … | ORD-VOLUME, ORD-CYCLE, ORD-BACKLOG, ORD-FILL, SVC-OTIF, SVC-COMPLAINTS, COST-HANDLING |
| SKU | Артикул (SKU) | идентификатор | article, artikelnummer, artikel … | INV-STOCKOUT, WH-ONTIME-SHIP, ORD-CYCLE, ORD-BACKLOG, ORD-FILL, SVC-OTIF |
| WarehouseID | Склад | идентификатор | warehouse, magazijn, site … | INV-STOCKOUT |
| OrderDate | Дата заказа | дата | orderdatedateorders, orderdatetime, orderedat … | INV-STOCKOUT, WH-ONTIME-SHIP, ORD-VOLUME, ORD-CYCLE, ORD-BACKLOG, ORD-FILL, ORD-CANCEL, SVC-OTIF, SVC-COMPLAINTS |
| PromisedShipDate | Обещанная дата отгрузки | дата | plannedshipdate, requestedshipdate, geplandeverzenddatum … | WH-ONTIME-SHIP, ORD-FILL |
| PromisedDeliveryDate | Обещанная дата доставки | дата | promiseddate, requesteddeliverydate, gewensteleverdatum … | TR-CARRIER-OT, SVC-OTIF |
| PromisedShipDays | Плановый срок отгрузки, дней от заказа | число | daysforshipmentscheduled, scheduledshippingdays, plannedshippingdays … | — |
| ShipDate | Дата отгрузки | дата и время | shippeddate, verzenddatum, датаотгрузки … | — |
| DeliveryDate | Дата доставки (может быть пустым) | дата и время | delivereddate, actualdeliverydate, leverdatum … | — |
| OrderedQuantity | Заказано | количество | ordered, orderqty, besteld … | WH-ONTIME-SHIP, ORD-VOLUME, ORD-CYCLE, ORD-BACKLOG, ORD-FILL, ORD-CANCEL, SVC-OTIF |
| ShippedQuantity | Отгружено | количество | shipped, shippedqty, verzonden … | — |
| DeliveredQuantity | Доставлено клиенту (может быть пустым) | количество | delivered, deliveredqty, qtydelivered … | — |
| UnitPrice | Цена продажи единицы | деньги | salesprice, price, verkoopprijs … | — |
| LineValue | Стоимость строки за период | деньги | lineamount, regelwaarde, стоимостьстроки … | — |
| Currency | Валюта | валюта | wahrg, valuta, валюта … | — |
| Status | Статус | категория | orderstatus, статус, auftragsstatus … | WH-ONTIME-SHIP, ORD-VOLUME, ORD-CYCLE, ORD-BACKLOG, ORD-FILL, ORD-CANCEL, SVC-OTIF, SVC-COMPLAINTS, COST-HANDLING |
| CancellationReason | Причина отмены (может быть пустым) | категория | cancelreason, redenannulering, причинаотмены … | ORD-CANCEL |
| UnitOfMeasure | Единица измерения | единица | uom, eenheid, единицаизмерения … | — |
| ItemType | Вид позиции (может быть пустым) | категория | linetype, typpolozky, tipodeartigo … | — |
| DropShip | Прямая поставка (может быть пустым) | категория | primadodavka, enviodireto, streckengeschaft | — |
| CancelledQuantity | Отменено, шт. (может быть пустым) | количество | canceledquantity, cancelledqty, canceledqty … | ORD-CYCLE, ORD-BACKLOG, ORD-FILL, SVC-OTIF |
| PriceUnit | Единица цены (цена указана за N единиц) (может быть пустым) | число | pricingunit, priceper, pricequantity … | — |

## Шапки заказов клиентов (`order_headers`)

Одна строка: Один заказ (даты и статус — на весь заказ). Ключ: OrderID.

| Поле | Название | Тип | Синонимы | Нужно методам |
|---|---|---|---|---|
| OrderID | Номер заказа | идентификатор | ordernumber, ordernummer, order … | — |
| CustomerID | Клиент (может быть пустым) | идентификатор | customer, client, klant … | — |
| WarehouseID | Склад | идентификатор | warehouse, magazijn, site … | — |
| OrderDate | Дата заказа | дата | orderdatedateorders, orderdatetime, orderedat … | — |
| PromisedShipDate | Обещанная дата отгрузки | дата | plannedshipdate, requestedshipdate, geplandeverzenddatum … | — |
| PromisedDeliveryDate | Обещанная дата доставки | дата | promiseddate, requesteddeliverydate, gewensteleverdatum … | — |
| ShipDate | Дата отгрузки | дата и время | shippeddate, verzenddatum, датаотгрузки … | — |
| DeliveryDate | Дата доставки (может быть пустым) | дата и время | delivereddate, actualdeliverydate, leverdatum … | — |
| Status | Статус | категория | orderstatus, статус, auftragsstatus … | — |
| CancellationReason | Причина отмены (может быть пустым) | категория | cancelreason, redenannulering, причинаотмены … | — |

## Отгрузки (`shipments`)

Одна строка: Одна отгрузка строки заказа. Ключ: ShipmentID.

| Поле | Название | Тип | Синонимы | Нужно методам |
|---|---|---|---|---|
| ShipmentID | Номер отгрузки | идентификатор | shipment, deliverynumber, zending … | WH-SHIP-CYCLE, ORD-CYCLE, ORD-BACKLOG, ORD-FILL, TR-TRANSIT, TR-FREIGHT, TR-CARRIER-OT, QA-DEFECT |
| OrderLineID | Строка заказа | идентификатор | orderline, orderregel, orderlinenumber … | WH-ONTIME-SHIP, ORD-CYCLE, ORD-BACKLOG, ORD-FILL, TR-CARRIER-OT, SVC-OTIF, COST-HANDLING |
| OrderID | Номер заказа | идентификатор | ordernumber, ordernummer, order … | — |
| LineNumber | Номер строки в заказе | идентификатор | orderitemid, lineno, linenr … | — |
| SKU | Артикул (SKU) | идентификатор | article, artikelnummer, artikel … | INV-FSN, INV-MOVEMENT, INV-TURNOVER, WH-ONTIME-SHIP, ORD-CYCLE, ORD-BACKLOG, ORD-FILL, SVC-OTIF, SVC-RETURNS |
| WarehouseID | Склад | идентификатор | warehouse, magazijn, site … | INV-FSN, INV-TURNOVER, COST-HANDLING |
| ShipDate | Дата отгрузки | дата и время | shippeddate, verzenddatum, датаотгрузки … | INV-FSN, INV-MOVEMENT, INV-TURNOVER, WH-SHIP-CYCLE, WH-ONTIME-SHIP, ORD-CYCLE, ORD-BACKLOG, ORD-FILL, TR-TRANSIT, TR-CARRIER-OT, SVC-OTIF, SVC-RETURNS, COST-HANDLING |
| DeliveryDate | Дата доставки (может быть пустым) | дата и время | delivereddate, actualdeliverydate, leverdatum … | ORD-CYCLE, TR-TRANSIT, TR-CARRIER-OT, SVC-OTIF |
| CarrierPlannedDeliveryDate | Плановая дата доставки перевозчика (может быть пустым) | дата | carriereta, planneddeliverydate, geplandeleverdatumvervoerder … | TR-CARRIER-OT |
| ShippedQuantity | Отгружено | количество | shipped, shippedqty, verzonden … | INV-FSN, INV-MOVEMENT, INV-TURNOVER, WH-ONTIME-SHIP, ORD-CYCLE, ORD-BACKLOG, ORD-FILL, TR-CARRIER-OT, SVC-OTIF, SVC-RETURNS, COST-HANDLING, QA-DEFECT |
| DeliveredQuantity | Доставлено клиенту (может быть пустым) | количество | delivered, deliveredqty, qtydelivered … | SVC-OTIF |
| CarrierID | Перевозчик | идентификатор | carrier, vervoerder, transporteur … | TR-TRANSIT, TR-CARRIER-OT |
| PromisedShipDate | Обещанная дата отгрузки | дата | plannedshipdate, requestedshipdate, geplandeverzenddatum … | — |
| FreightCost | Стоимость перевозки | деньги | freight, vrachtkosten, стоимостьперевозки … | — |
| Currency | Валюта | валюта | wahrg, valuta, валюта … | — |
| UnitOfMeasure | Единица измерения | единица | uom, eenheid, единицаизмерения … | — |

## Строки закупочных заказов (`purchase_orders`)

Одна строка: Одна строка закупки. Ключ: POLineID.

| Поле | Название | Тип | Синонимы | Нужно методам |
|---|---|---|---|---|
| POLineID | Строка закупочного заказа | идентификатор | poline, purchaseorderline, inkooporderregel … | SUP-ONTIME, SUP-LEADTIME, SUP-ACCEPT, SUP-PO-VAR, SUP-OPEN-PO |
| POID | Номер закупочного заказа | идентификатор | purchaseorder, ponumber, inkooporder … | — |
| SupplierID | Поставщик | идентификатор | supplier, vendor, suppliercode … | INV-ROP, SUP-ONTIME, SUP-LEADTIME, SUP-ACCEPT, SUP-PO-VAR, SUP-OPEN-PO |
| SKU | Артикул (SKU) | идентификатор | article, artikelnummer, artikel … | INV-ROP, SUP-PO-VAR |
| WarehouseID | Склад | идентификатор | warehouse, magazijn, site … | — |
| PODate | Дата закупочного заказа | дата | purchaseorderdate, inkoopdatum, датазакупки … | INV-ROP, SUP-ONTIME, SUP-LEADTIME, SUP-PO-VAR, SUP-OPEN-PO |
| ExpectedReceiptDate | Ожидаемая дата прихода | дата | expecteddate, verwachteontvangstdatum, ожидаемаядатапоставки … | INV-ROP, SUP-ONTIME, SUP-LEADTIME, SUP-PO-VAR, SUP-OPEN-PO |
| OrderedQuantity | Заказано | количество | ordered, orderqty, besteld … | SUP-ONTIME, SUP-LEADTIME, SUP-PO-VAR, SUP-OPEN-PO |
| UnitCost | Себестоимость единицы | деньги | costprice, costperunit, purchasecost … | SUP-ONTIME, SUP-LEADTIME, SUP-PO-VAR, SUP-OPEN-PO |
| Currency | Валюта | валюта | wahrg, valuta, валюта … | SUP-PO-VAR |
| ArrivalTime | Время прибытия | дата и время | arrival, aankomsttijd, времяприбытия … | — |
| ReceivedQuantity | Получено | количество | received, receivedqty, ontvangen … | — |
| Status | Статус | категория | orderstatus, статус, auftragsstatus … | SUP-OPEN-PO |
| UnitOfMeasure | Единица измерения | единица | uom, eenheid, единицаизмерения … | — |
| DropShip | Прямая поставка (может быть пустым) | категория | primadodavka, enviodireto, streckengeschaft | — |
| PriceUnit | Единица цены (цена указана за N единиц) (может быть пустым) | число | pricingunit, priceper, pricequantity … | — |

## Приёмки (`receipts`)

Одна строка: Одна приёмка строки закупки. Ключ: ReceiptID.

| Поле | Название | Тип | Синонимы | Нужно методам |
|---|---|---|---|---|
| ReceiptID | Номер приёмки | идентификатор | receipt, goodsreceipt, ontvangst … | INV-AGING, WH-DOCK, WH-RECEIVING, SUP-ONTIME, SUP-LEADTIME, SUP-ACCEPT, SUP-PO-VAR, SUP-OPEN-PO |
| POLineID | Строка закупочного заказа | идентификатор | poline, purchaseorderline, inkooporderregel … | SUP-ONTIME, SUP-LEADTIME, SUP-ACCEPT, SUP-PO-VAR, SUP-OPEN-PO |
| POID | Номер закупочного заказа | идентификатор | purchaseorder, ponumber, inkooporder … | — |
| LineNumber | Номер строки в заказе | идентификатор | orderitemid, lineno, linenr … | — |
| SKU | Артикул (SKU) | идентификатор | article, artikelnummer, artikel … | INV-MOVEMENT, INV-AGING, WH-RECEIVING, SUP-PO-VAR |
| WarehouseID | Склад | идентификатор | warehouse, magazijn, site … | INV-AGING, WH-DOCK, WH-RECEIVING |
| ArrivalTime | Время прибытия | дата и время | arrival, aankomsttijd, времяприбытия … | INV-MOVEMENT, INV-AGING, WH-DOCK, WH-RECEIVING, SUP-ONTIME, SUP-LEADTIME, SUP-PO-VAR, SUP-OPEN-PO |
| UnloadEndTime | Конец разгрузки (может быть пустым) | дата и время | unloadend, eindelossen, конецразгрузки … | WH-DOCK |
| PutawayStartTime | Начало размещения (может быть пустым) | дата и время | putawaystart, startwegzetten, началоразмещения … | WH-DOCK |
| PutawayEndTime | Конец размещения | дата и время | putawayend, putawaytime, eindewegzetten … | INV-AGING, WH-DOCK |
| ReceivedQuantity | Получено | количество | received, receivedqty, ontvangen … | INV-MOVEMENT, INV-AGING, WH-RECEIVING, SUP-ONTIME, SUP-LEADTIME, SUP-ACCEPT, SUP-PO-VAR, SUP-OPEN-PO |
| UnitOfMeasure | Единица измерения | единица | uom, eenheid, единицаизмерения … | — |

## Входной контроль (`inbound_inspections`)

Одна строка: Одна проверка товара при приёмке: проверено и принято. Ключ: InspectionID.

| Поле | Название | Тип | Синонимы | Нужно методам |
|---|---|---|---|---|
| InspectionID | Номер проверки | идентификатор | inspection, inspectie, проверка … | — |
| ReceiptID | Номер приёмки | идентификатор | receipt, goodsreceipt, ontvangst … | INV-AGING, SUP-ACCEPT |
| InspectedQuantity | Проверено | количество | inspected, geinspecteerd, проверено … | INV-AGING, SUP-ACCEPT |
| AcceptedQuantity | Принято при контроле | количество | accepted, goedgekeurd, принятоприконтроле … | INV-AGING, SUP-ACCEPT |
| RejectReason | Причина отказа (может быть пустым) | категория | afkeurreden, причинаотказа, ablehnungsgrund … | SUP-ACCEPT |
| DefectiveQuantity | Дефектных | количество | defects, defective, defect … | — |
| SKU | Артикул (SKU) | идентификатор | article, artikelnummer, artikel … | — |
| SupplierID | Поставщик | идентификатор | supplier, vendor, suppliercode … | SUP-ACCEPT |
| InspectionDate | Дата проверки | дата и время | inspectiedatum, датапроверки, prufdatum … | — |
| POID | Номер закупочного заказа | идентификатор | purchaseorder, ponumber, inkooporder … | — |
| LineNumber | Номер строки в заказе | идентификатор | orderitemid, lineno, linenr … | — |
| WarehouseID | Склад | идентификатор | warehouse, magazijn, site … | — |
| LotNumber | Партия (может быть пустым) | текст | lot, batch, batchnumber … | — |
| UnitOfMeasure | Единица измерения | единица | uom, eenheid, единицаизмерения … | — |

## Счета поставщиков (`supplier_invoices`)

Одна строка: Одна строка счёта. Ключ: InvoiceLineID.

| Поле | Название | Тип | Синонимы | Нужно методам |
|---|---|---|---|---|
| InvoiceLineID | Строка счёта | идентификатор | invoiceline, factuurregel, строкасчета … | — |
| POLineID | Строка закупочного заказа | идентификатор | poline, purchaseorderline, inkooporderregel … | SUP-PO-VAR |
| InvoicedQuantity | Количество по счёту (может быть пустым) | количество | invoicedqty, gefactureerdaantal, количествопосчету … | SUP-PO-VAR |
| InvoicedUnitCost | Цена единицы по счёту (может быть пустым) | деньги | invoiceprice, factuurprijs, ценапосчету … | SUP-PO-VAR |
| Currency | Валюта | валюта | wahrg, valuta, валюта … | SUP-PO-VAR |
| POID | Номер закупочного заказа | идентификатор | purchaseorder, ponumber, inkooporder … | — |
| SKU | Артикул (SKU) | идентификатор | article, artikelnummer, artikel … | — |
| UnitOfMeasure | Единица измерения | единица | uom, eenheid, единицаизмерения … | — |
| PriceUnit | Единица цены (цена указана за N единиц) (может быть пустым) | число | pricingunit, priceper, pricequantity … | — |

## Складские операции (`operations`)

Одна строка: Одна операция сотрудника. Ключ: OperationID.

| Поле | Название | Тип | Синонимы | Нужно методам |
|---|---|---|---|---|
| OperationID | Номер операции | идентификатор | task, taskid, taak … | WH-PICK-RATE, WH-PACK-RATE, WF-PRODUCTIVITY |
| OperationType | Тип операции | категория | tasktype, activity, activiteit … | WH-PICK-RATE, WH-PACK-RATE, WH-SHIP-CYCLE, WF-PRODUCTIVITY |
| ReferenceID | Ссылка операции на документ | идентификатор | reference, referentie, документ … | WH-SHIP-CYCLE |
| SKU | Артикул (SKU) | идентификатор | article, artikelnummer, artikel … | — |
| WarehouseID | Склад | идентификатор | warehouse, magazijn, site … | — |
| EmployeeID | Сотрудник | идентификатор | employee, user, operator … | WH-PICK-RATE, WH-PACK-RATE, WF-PRODUCTIVITY, WF-UTILIZATION |
| ShiftID | Смена | идентификатор | shift, dienst, ploeg … | WF-PRODUCTIVITY, WF-UTILIZATION |
| StartTime | Начало операции | дата и время | start, begintijd, начало … | WH-PICK-RATE, WH-PACK-RATE, WF-PRODUCTIVITY, WF-UTILIZATION |
| EndTime | Конец операции | дата и время | end, eindtijd, конец … | WH-PICK-RATE, WH-PACK-RATE, WH-SHIP-CYCLE, WF-PRODUCTIVITY, WF-UTILIZATION |
| Quantity | Количество операции | количество | taskqty, operationqty, aantal … | WH-PICK-RATE, WH-PACK-RATE, WF-PRODUCTIVITY |
| PickErrorQuantity | Ошибок отбора (может быть пустым) | количество | pickerrors, pickingerrors, mispicks … | — |
| UnitOfMeasure | Единица измерения | единица | uom, eenheid, единицаизмерения … | — |
| RelatedOperationID | Исправляемая операция (может быть пустым) | идентификатор | reftaskid, relatedtask, originaltask … | — |
| Status | Статус | категория | orderstatus, статус, auftragsstatus … | — |

## Смены (`shifts`)

Одна строка: Одна смена сотрудника. Ключ: ShiftID.

| Поле | Название | Тип | Синонимы | Нужно методам |
|---|---|---|---|---|
| ShiftID | Смена | идентификатор | shift, dienst, ploeg … | COST-HANDLING, WF-PRODUCTIVITY, WF-UTILIZATION, WF-OVERTIME |
| EmployeeID | Сотрудник | идентификатор | employee, user, operator … | COST-HANDLING, WF-PRODUCTIVITY, WF-UTILIZATION, WF-OVERTIME |
| WarehouseID | Склад | идентификатор | warehouse, magazijn, site … | COST-HANDLING, WF-PRODUCTIVITY, WF-UTILIZATION, WF-OVERTIME |
| ShiftDate | Дата смены (может быть пустым) | дата | schichtdatum, dienstdatum, datumdienst … | — |
| ShiftStart | Начало смены | дата и время | begindienst, началосмены, starttime … | COST-HANDLING, WF-PRODUCTIVITY, WF-UTILIZATION, WF-OVERTIME |
| ShiftEnd | Конец смены | дата и время | eindedienst, конецсмены, endtime … | COST-HANDLING, WF-PRODUCTIVITY, WF-UTILIZATION, WF-OVERTIME |
| BreakMinutes | Перерыв, минут (может быть пустым) | число | break, pauze, перерыв … | COST-HANDLING, WF-PRODUCTIVITY, WF-UTILIZATION, WF-OVERTIME |
| HourlyRate | Ставка в час | ставка | uurtarief, ставкавчас, stundenlohn … | COST-HANDLING, WF-PRODUCTIVITY, WF-UTILIZATION, WF-OVERTIME |
| Currency | Валюта | валюта | wahrg, valuta, валюта … | COST-HANDLING, WF-OVERTIME |
| WorkedHours | Часы по табелю (может быть пустым) | число | hours, timmar, arbetadetimmar … | — |
| PayType | Вид часов (может быть пустым) | текст | wagetype, hourtype, loneart … | — |
| TimeZone | Часовой пояс (может быть пустым) | текст | tz, fusoorario, zonahoraria … | — |
| BreakStart | Начало перерыва (может быть пустым) | дата и время | pausestart, beginpauze, началоперерыва | — |
| BreakEnd | Конец перерыва (может быть пустым) | дата и время | pauseend, eindepauze, конецперерыва | — |

## Контроль качества отгрузок (`quality`)

Одна строка: Одна проверка отгрузки: проверено, дефектных, причина. Ключ: InspectionID.

| Поле | Название | Тип | Синонимы | Нужно методам |
|---|---|---|---|---|
| InspectionID | Номер проверки | идентификатор | inspection, inspectie, проверка … | WH-PICK-ACC, QA-DEFECT, QA-CONTROL |
| ShipmentID | Номер отгрузки | идентификатор | shipment, deliverynumber, zending … | WH-PICK-ACC, QA-DEFECT |
| SKU | Артикул (SKU) | идентификатор | article, artikelnummer, artikel … | QA-DEFECT, QA-CONTROL |
| InspectionDate | Дата проверки | дата и время | inspectiedatum, датапроверки, prufdatum … | QA-DEFECT, QA-PARETO, QA-CONTROL |
| InspectedQuantity | Проверено | количество | inspected, geinspecteerd, проверено … | WH-PICK-ACC, QA-DEFECT, QA-CONTROL |
| DefectiveQuantity | Дефектных | количество | defects, defective, defect … | WH-PICK-ACC, QA-DEFECT, QA-PARETO, QA-CONTROL |
| ErrorCategory | Категория ошибки | категория | errortype, defecttype, reasoncode … | WH-PICK-ACC, QA-PARETO |

## Находки контроля качества (`quality_findings`)

Одна строка: Одна находка проверки: товар, код дефекта, единиц. Ключ: InspectionID.

| Поле | Название | Тип | Синонимы | Нужно методам |
|---|---|---|---|---|
| InspectionID | Номер проверки | идентификатор | inspection, inspectie, проверка … | — |
| SKU | Артикул (SKU) | идентификатор | article, artikelnummer, artikel … | — |
| ErrorCategory | Категория ошибки | категория | errortype, defecttype, reasoncode … | — |
| DefectiveQuantity | Дефектных | количество | defects, defective, defect … | — |

## Счета перевозчиков (`freight`)

Одна строка: Одна строка счёта. Ключ: InvoiceLineID.

| Поле | Название | Тип | Синонимы | Нужно методам |
|---|---|---|---|---|
| InvoiceLineID | Строка счёта | идентификатор | invoiceline, factuurregel, строкасчета … | — |
| ShipmentID | Номер отгрузки | идентификатор | shipment, deliverynumber, zending … | TR-FREIGHT |
| CarrierID | Перевозчик | идентификатор | carrier, vervoerder, transporteur … | TR-FREIGHT |
| DistanceKm | Расстояние, км (может быть пустым) | число | distance, afstand, расстояние … | TR-FREIGHT |
| WeightKg | Вес, кг (может быть пустым) | число | weight, gewicht, вес … | TR-FREIGHT |
| FreightCost | Стоимость перевозки | деньги | freight, vrachtkosten, стоимостьперевозки … | TR-FREIGHT |
| Currency | Валюта | валюта | wahrg, valuta, валюта … | TR-FREIGHT |
| ShipDate | Дата отгрузки | дата и время | shippeddate, verzenddatum, датаотгрузки … | — |
| DeliveryDate | Дата доставки (может быть пустым) | дата и время | delivereddate, actualdeliverydate, leverdatum … | — |
| CarrierPlannedDeliveryDate | Плановая дата доставки перевозчика (может быть пустым) | дата | carriereta, planneddeliverydate, geplandeleverdatumvervoerder … | — |
| OrderID | Номер заказа | идентификатор | ordernumber, ordernummer, order … | — |

## Прогнозы спроса (`forecasts`)

Одна строка: SKU × дата выпуска × прогнозный период. Ключ: SKU, ForecastDate, TargetPeriod.

| Поле | Название | Тип | Синонимы | Нужно методам |
|---|---|---|---|---|
| SKU | Артикул (SKU) | идентификатор | article, artikelnummer, artikel … | DEM-ACCURACY |
| ForecastDate | Дата выпуска прогноза | дата | forecastcreated, prognosedatum, датапрогноза … | DEM-ACCURACY |
| TargetPeriod | Период, на который прогноз | дата | forecastperiod, prognoseperiode, прогнозныипериод … | DEM-ACCURACY |
| ForecastQuantity | Прогноз | количество | forecast, forecastqty, prognose … | DEM-ACCURACY |
| WarehouseID | Склад | идентификатор | warehouse, magazijn, site … | DEM-ACCURACY |
| UnitOfMeasure | Единица измерения | единица | uom, eenheid, единицаизмерения … | — |

## Возвраты клиентов (`returns`)

Одна строка: Один возврат. Ключ: ReturnID.

| Поле | Название | Тип | Синонимы | Нужно методам |
|---|---|---|---|---|
| ReturnID | Номер возврата | идентификатор | return, retour, rma … | SVC-RETURNS |
| OrderLineID | Строка заказа | идентификатор | orderline, orderregel, orderlinenumber … | SVC-RETURNS |
| OrderID | Номер заказа | идентификатор | ordernumber, ordernummer, order … | — |
| LineNumber | Номер строки в заказе | идентификатор | orderitemid, lineno, linenr … | — |
| ShipmentID | Номер отгрузки | идентификатор | shipment, deliverynumber, zending … | — |
| SKU | Артикул (SKU) | идентификатор | article, artikelnummer, artikel … | SVC-RETURNS |
| ReturnDate | Дата возврата | дата | retourdatum, датавозврата, rmadate … | SVC-RETURNS |
| ReturnedQuantity | Возвращено | количество | returned, returnedqty, geretourneerd … | SVC-RETURNS |
| ReturnReason | Причина возврата (может быть пустым) | категория | retourreden, причинавозврата, redenretour … | SVC-RETURNS |
| UnitOfMeasure | Единица измерения | единица | uom, eenheid, единицаизмерения … | — |

## Жалобы клиентов (`complaints`)

Одна строка: Одна жалоба. Ключ: ComplaintID.

| Поле | Название | Тип | Синонимы | Нужно методам |
|---|---|---|---|---|
| ComplaintID | Номер жалобы | идентификатор | complaint, klacht, жалоба … | SVC-COMPLAINTS |
| ComplaintDate | Дата жалобы | дата | klachtdatum, датажалобы, reklamationsdatum … | SVC-COMPLAINTS |
| CustomerID | Клиент (может быть пустым) | идентификатор | customer, client, klant … | SVC-COMPLAINTS |
| OrderID | Номер заказа | идентификатор | ordernumber, ordernummer, order … | SVC-COMPLAINTS |
| Category | Категория (может быть пустым) | категория | productcategory, categorie, категория … | SVC-COMPLAINTS |

## Затраты склада (без оплаты труда) (`warehouse_costs`)

Одна строка: Статья затрат × склад × период. Ключ: Period, WarehouseID, CostType.

| Поле | Название | Тип | Синонимы | Нужно методам |
|---|---|---|---|---|
| Period | Период | дата | month, maand, periode … | COST-HANDLING, COST-VARIANCE |
| WarehouseID | Склад | идентификатор | warehouse, magazijn, site … | COST-HANDLING, COST-VARIANCE |
| CostType | Статья затрат | категория | costcategory, kostensoort, статьязатрат … | COST-HANDLING, COST-VARIANCE |
| Amount | Сумма затрат | деньги | costamount, bedrag, суммазатрат … | COST-HANDLING, COST-VARIANCE |
| Currency | Валюта | валюта | wahrg, valuta, валюта … | COST-HANDLING, COST-VARIANCE |
| BudgetAmount | Бюджет | деньги | budget, бюджет, plan … | COST-VARIANCE |

## Бюджет затрат (`budgets`)

Одна строка: Статья затрат × склад × период. Ключ: Period, WarehouseID, CostType.

| Поле | Название | Тип | Синонимы | Нужно методам |
|---|---|---|---|---|
| Period | Период | дата | month, maand, periode … | COST-VARIANCE |
| WarehouseID | Склад | идентификатор | warehouse, magazijn, site … | COST-VARIANCE |
| CostType | Статья затрат | категория | costcategory, kostensoort, статьязатрат … | COST-VARIANCE |
| BudgetAmount | Бюджет | деньги | budget, бюджет, plan … | COST-VARIANCE |
| Currency | Валюта | валюта | wahrg, valuta, валюта … | COST-VARIANCE |

## Курсы валют (`fx_rates`)

Одна строка: Курс одной валюты за месяц. Ключ: Period.

| Поле | Название | Тип | Синонимы | Нужно методам |
|---|---|---|---|---|
| Period | Период | дата | month, maand, periode … | — |
| Currency | Валюта | валюта | wahrg, valuta, валюта … | — |
| BaseCurrency | Валюта пересчёта (может быть пустым) | валюта | targetcurrency, tocurrency, reportingcurrency … | — |
| AverageRate | Средний курс за месяц | число | averageexchangerate, monthlyaveragerate, avgrate … | — |
| MonthEndRate | Курс на конец месяца (может быть пустым) | число | closingrate, endofmonthrate, kurzkposlednimudnimesice … | — |
