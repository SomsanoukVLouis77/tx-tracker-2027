import logging 
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

def is_valid_amount(amount: float) -> bool:
    """Return True if a transaction amount is valid (positive)."""
    return amount > 0.0

def is_large_tx(amount: float, threshold: float = 5000.0) -> bool:
    """Return True if a transaction amount exceeds the review threshold."""
    return amount > threshold
    
def format_alert(merchant: str, amount: float) -> str:
    return f"Review needed: {merchant} (${amount:,.2f})"

def main() -> None:
    tx = {"merchant": "Melbourne Electronics", "category": "Tech", "amount": -50.0}

    if not is_valid_amount(tx["amount"]):
        logging.error(f"Invalid transaction amount: {tx['amount']} for {tx['merchant']}")
    elif is_large_tx(tx["amount"]): 
        logging.warning(format_alert(tx["merchant"], tx["amount"]))
    else:
        logging.info(f"OK: {tx['merchant']} (${tx['amount']:,.2f})")

if __name__ == "__main__":
    main()