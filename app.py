import logging
from typing import Any 
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

def is_valid_amount(amount: float) -> bool:
    """Return True if a transaction amount is valid (positive)."""
    return amount > 0.0

def is_large_tx(amount: float, threshold: float = 5000.0) -> bool:
    """Return True if a transaction amount exceeds the review threshold."""
    return amount > threshold
    
def format_alert(merchant: str, amount: float) -> str:
    return f"Review needed: {merchant} (${amount:,.2f})"

def summarize_by_category(transactions: list[dict[str, Any]]) -> dict[str, float]:
    """Sum valid transaction amounts by category."""
    totals: dict[str, float] = {}
    for tx in transactions:
        category = tx["category"]
        totals[category] = totals.get(category, 0.0) + tx["amount"]
    return totals

def main() -> None:
    transactions: list[dict[str, Any]] = [
        {"merchant": "Melbourne Electromics", "category": "Tech", "amount": 5400.50},
        {"merchant": "Woolworths", "category": "Groceries", "amount": 85.20},
        {"merchant": "Bad Charge", "category": "Tech", "amount": -50.00},
        {"merchant": "Zero Test", "category": "Food", "amount": 0.00},
        {"merchant": "Coles", "category": "Groceries", "amount": 114.80},
        {"merchant": "Office Coffee", "category": "Food", "amount": 6.50},
    ]
    for tx in transactions:
        if not is_valid_amount(tx["amount"]):
            logging.error(f"Invalid transaction amount: {tx['amount']} for {tx['merchant']}")
        elif is_large_tx(tx["amount"]):
            logging.warning(format_alert(tx["merchant"], tx["amount"]))
        else:
            logging.info(f"OK: {tx['merchant']} (${tx['amount']:,.2f})")

    valid_txs = [tx for tx in transactions if is_valid_amount(tx["amount"])]
    totals = summarize_by_category(valid_txs)

    for category, total in totals.items():
        logging.info(f"Category total - {category}: ${total:,.2f}")
    logging.info(f"Grand total: ${sum(totals.values()):,.2f}")
        
if __name__ == "__main__":
    main()