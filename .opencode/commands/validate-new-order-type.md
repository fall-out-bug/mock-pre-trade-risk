# /validate-new-order-type

Проверить новый тип ордера на соответствие risk-rules.

## Когда использовать

Когда нужно добавить новый тип ордера в систему.

## Шаги

1. Прочитать описание типа из `orders/types/`
2. Сверить с `api/order-spec.yaml` — все ли поля на месте?
3. Проверить по `risk-rules/`
4. Записать результат в audit-log

## Пример запроса

```
/validate-new-order-type synthetic-conditional
```

## Ожидаемый результат

JSON с полями:
- `valid` (bool)
- `risk_score` (float)
- `issues` (list)
