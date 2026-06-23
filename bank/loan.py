"""Máy tính khoản vay: tính khoản trả hàng tháng và tổng lãi."""

from __future__ import annotations


def monthly_payment(principal: float, annual_rate: float, months: int) -> float:
    """Tính số tiền phải trả mỗi tháng cho khoản vay trả góp đều.

    Args:
        principal: Số tiền vay gốc (> 0).
        annual_rate: Lãi suất năm dạng thập phân, ví dụ 0.12 cho 12%/năm.
        months: Số tháng vay (> 0).

    Returns:
        Số tiền phải trả mỗi tháng.
    """
    if principal <= 0:
        raise ValueError("Số tiền vay phải lớn hơn 0")
    if months <= 0:
        raise ValueError("Số tháng vay phải lớn hơn 0")

    monthly_rate = annual_rate / 12
    if monthly_rate == 0:
        return principal / months

    factor = (1 + monthly_rate) ** months
    return principal * monthly_rate * factor / (factor - 1)


def total_interest(principal: float, annual_rate: float, months: int) -> float:
    """Tính tổng tiền lãi phải trả trong suốt khoản vay."""
    payment = monthly_payment(principal, annual_rate, months)
    return payment * months - principal


if __name__ == "__main__":
    payment = monthly_payment(100_000_000, 0.12, 24)
    print(f"Trả hàng tháng: {payment:,.0f} d")
    print(f"Tổng lãi: {total_interest(100_000_000, 0.12, 24):,.0f} d")