import csv 
import logging
from pathlib import Path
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

def load_transactions(file_path: Path) -> list[dict[str, Any]]:
    """Read and clean transaction rows from a CSV file."""
    transactions: list[dict[str, Any]] = []

    with file_path.open(mode="r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row_num, row in enumerate(reader, start=2):
            merchant = (row.get("merchant") or "").strip()
            category = (row.get("category") or "").strip() or "Uncategorized"
            raw_amount = (row.get("amount") or "").strip()

            try:
                amount = float(raw_amount)
            except ValueError:
                logging.error(f"Row {row_num}: Invalid amount '{raw_amount}' for merchant '{merchant}'")
                continue

            transactions.append(
                {
                    "date": (row.get("date") or "").strip(),
                    "merchant": merchant,
                    "category": category,
                    "amount": amount,
                }
            )
    return transactions


def main() -> None:
    data_path = Path("data/transactions.csv")
    transactions = load_transactions(data_path)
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