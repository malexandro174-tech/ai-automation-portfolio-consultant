---
doc_id: case-stock-cover-alerts
title: Контроль остатков WB и Ozon
category: portfolio
source_type: public_readme_summary
source_url: https://github.com/malexandro174-tech/marketplace-stock-control/blob/a74841c53d33b9e4620604a63125ab68a79f7113/README.md
updated_at: '2026-12-11'
version: 1.0.0
confidentiality: public
public_safe: true
tags:
- остатки
- артикулы
- маркетплейсы
- пополнение
- сверка
case_type: implemented
case_id: case-stock-cover-alerts
---
# Контроль остатков WB и Ozon

## Проблема
Руководитель продаж вручную сверяет остатки с продажами и рискует заметить дефицит после срока заказа новой партии.
## Реализованное решение
Панель объединяет нормализованные выгрузки WB и Ozon, считает запас в днях и останавливает прогноз для строк, которые расходятся с независимым контрольным отчётом.
## Безопасность и ограничения
Продемонстрированы синтетические CSV, сверка независимых источников и локальный журнал. Получение данных из живых кабинетов маркетплейсов и доставка сообщения в рабочий чат здесь не проверялись.

## Материалы проекта
[Репозиторий, раскадровка и результаты прогона](https://github.com/malexandro174-tech/marketplace-stock-control/blob/a74841c53d33b9e4620604a63125ab68a79f7113/README.md)
