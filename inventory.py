def remaining_stock(available: int, quantity: int) -> int:
    """Return the balance for a purchase of at most 10 units from valid stock."""
    if quantity <= 0:
        raise ValueError("Quantity must be positive")
    if quantity > 10:
        raise ValueError("Order limit exceeded")
    if quantity > available:
        raise ValueError("Insufficient stock")
    return available - quantity
