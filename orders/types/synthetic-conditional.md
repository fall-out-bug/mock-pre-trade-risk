# Synthetic Conditional Order Type

## Описание

Синтетический условный ордер — комбинирует условие на цену с лимитом.

## Поля

| Поле | Тип | Описание | Обязательное |
|---|---|---|---|
| order_id | string | Уникальный ID ордера | Да |
| symbol | string | Тикер инструмента | Да |
| side | enum(buy, sell) | Сторона сделки | Да |
| quantity | integer | Количество лотов | Да |
| condition_type | enum(price_above, price_below) | Тип условия | Да |
| condition_value | decimal | Пороговое значение цены | Да |
| limit_price | decimal | Лимитная цена исполнения | Нет |
| **margin_ratio** | **decimal** | **Коэффициент маржи для расчёта риска** | **Нет** |
| time_in_force | enum(gtc, ioc, fok) | Время жизни ордера | Нет |

## Примечание

Поле `margin_ratio` используется для расчёта маржинальных требований при условном исполнении.

## Валидация

- `quantity > 0`
- `condition_value > 0`
- `limit_price >= 0` (если указан)
- `margin_ratio >= 0` (если указан)
