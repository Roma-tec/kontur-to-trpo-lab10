# Контур ТО · проект интерфейса системы ТОиР

![Главная: учебная диспетчерская](design/export/screens/S02_Dashboard_Dark.png)

**ТРПО / ЛР №10 / S2G11 / вариант 6.** Девять экранов в двух темах. Только дизайн и кликабельные переходы Figma, без базы данных и управления реальным оборудованием.

Демонстрационная линия: заявка №042 → установка ВУ-12 → наряд №117 → подтверждение закрытия.

## Документы

- [Векторный отчёт](reports/TRPO10-KonturTO-Report.pdf) · [все экраны](reports/TRPO10-KonturTO-Screens.pdf) · [диаграммы](reports/TRPO10-KonturTO-Diagrams.pdf)
- [Figma: локальный запуск](figma/README.md) · [GitHub: восстановление и private push](tools/publish/README.md) · [Быстрый старт Windows](START-HERE-WINDOWS.md)
- [Задание S2G11](https://drive.google.com/file/d/1LKaxo8MbDf1yFosvwtrVDc2rDXCJ_UfF/view)

| Экран | Светлый | Тёмный |
|---|---|---|
| S01 · Регистрация | [PNG](design/export/screens/S01_Register_Light.png) · [SVG](design/export/screens/S01_Register_Light.svg) | [PNG](design/export/screens/S01_Register_Dark.png) · [SVG](design/export/screens/S01_Register_Dark.svg) |
| S02 · Главная | [PNG](design/export/screens/S02_Dashboard_Light.png) · [SVG](design/export/screens/S02_Dashboard_Light.svg) | [PNG](design/export/screens/S02_Dashboard_Dark.png) · [SVG](design/export/screens/S02_Dashboard_Dark.svg) |
| S03 · Заявки | [PNG](design/export/screens/S03_Requests_Light.png) · [SVG](design/export/screens/S03_Requests_Light.svg) | [PNG](design/export/screens/S03_Requests_Dark.png) · [SVG](design/export/screens/S03_Requests_Dark.svg) |
| S04 · Реестр оборудования | [PNG](design/export/screens/S04_AssetRegistry_Light.png) · [SVG](design/export/screens/S04_AssetRegistry_Light.svg) | [PNG](design/export/screens/S04_AssetRegistry_Dark.png) · [SVG](design/export/screens/S04_AssetRegistry_Dark.svg) |
| S05 · Карточка оборудования | [PNG](design/export/screens/S05_AssetDetail_Light.png) · [SVG](design/export/screens/S05_AssetDetail_Light.svg) | [PNG](design/export/screens/S05_AssetDetail_Dark.png) · [SVG](design/export/screens/S05_AssetDetail_Dark.svg) |
| S06 · Наряды | [PNG](design/export/screens/S06_WorkOrders_Light.png) · [SVG](design/export/screens/S06_WorkOrders_Light.svg) | [PNG](design/export/screens/S06_WorkOrders_Dark.png) · [SVG](design/export/screens/S06_WorkOrders_Dark.svg) |
| S07 · Карточка наряда | [PNG](design/export/screens/S07_WorkOrderDetail_Light.png) · [SVG](design/export/screens/S07_WorkOrderDetail_Light.svg) | [PNG](design/export/screens/S07_WorkOrderDetail_Dark.png) · [SVG](design/export/screens/S07_WorkOrderDetail_Dark.svg) |
| S08 · Плановое ТО | [PNG](design/export/screens/S08_Planner_Light.png) · [SVG](design/export/screens/S08_Planner_Light.svg) | [PNG](design/export/screens/S08_Planner_Dark.png) · [SVG](design/export/screens/S08_Planner_Dark.svg) |
| S09 · Настройки | [PNG](design/export/screens/S09_Preferences_Light.png) · [SVG](design/export/screens/S09_Preferences_Light.svg) | [PNG](design/export/screens/S09_Preferences_Dark.png) · [SVG](design/export/screens/S09_Preferences_Dark.svg) |

## Проектирование

- [Контур ТО · проект интерфейса системы ТОиР](docs/00-full-report.md)
- [01 · Техническое задание](docs/01-tech-spec.md)
- [02 · Аналитическое исследование](docs/02-research.md)
- [03 · Пользовательские сценарии](docs/03-user-scenarios.md)
- [04 · Архитектура и User Flow](docs/04-ia-userflow.md)
- [05 · Прототипирование](docs/05-prototyping.md)
- [06 · Стилистика и UI-kit](docs/06-style-moodboard.md)
- [07 · Девять итоговых экранов](docs/07-screens.md)
- [08 · Анимация](docs/08-motion.md)
- [09 · Передача разработчикам](docs/09-handoff.md)
- [10 · Сдача и проверка](docs/10-report-and-delivery.md)

## Проверки и границы

Node-мок импортирует 18 экранов, 27 досок и 160 зон навигации. Отдельно проверены отказ от импорта в непустой файл и закрытие оверлея. Реальный Present не проверялся. PDF векторный; ФИО и группа не назначены. Git bundle проверен чистым клоном, локальным bare push и сравнением истории; внешняя публикация не проводилась.
