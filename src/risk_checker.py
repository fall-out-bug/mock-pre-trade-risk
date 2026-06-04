#!/usr/bin/env python3
"""Risk checker — заглушка для практикума."""

import json
from pathlib import Path


def load_rules():
    """Загрузить risk-rules."""
    rules_dir = Path(__file__).parent.parent / "risk-rules"
    rules = {}
    for f in rules_dir.glob("*.json"):
        with open(f) as fh:
            rules[f.stem] = json.load(fh)
    return rules


def validate_order(order: dict) -> dict:
    """Валидировать ордер. Возвращает результат проверки."""
    rules = load_rules()
    result = {
        "order_id": order.get("order_id"),
        "result": "approved",
        "risk_score": 0.0,
        "reasons": [],
    }
    
    # TODO: реализовать проверки
    # 1. max-order-size
    # 2. position-limits
    # 3. sector-concentration
    # 4. volatility-threshold
    
    return result


if __name__ == "__main__":
    # Пример использования
    sample_order = {
        "order_id": "ord-test-001",
        "symbol": "AAPL",
        "side": "buy",
        "quantity": 100,
        "condition_type": "price_above",
        "condition_value": 150,
    }
    print(json.dumps(validate_order(sample_order), indent=2, ensure_ascii=False))
