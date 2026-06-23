"""Định nghĩa lớp Account quản lý số dư của một tài khoản ngân hàng."""

from __future__ import annotations


class Account:
    """Một tài khoản ngân hàng với các thao tác cơ bản.

    Attributes:
        owner: Tên chủ tài khoản.
        balance: Số dư hiện tại (không âm).
    """

    def __init__(self, owner: str, balance: float = 0.0) -> None:
        if balance < 0:
            raise ValueError("Số dư khởi tạo không được âm")
        self.owner = owner
        self.balance = balance

    def deposit(self, amount: float) -> float:
        """Nạp `amount` vào tài khoản và trả về số dư mới."""
        if amount <= 0:
            raise ValueError("Số tiền nạp phải lớn hơn 0")
        self.balance += amount
        return self.balance

    def withdraw(self, amount: float) -> float:
        """Rút `amount` khỏi tài khoản và trả về số dư mới."""
        if amount <= 0:
            raise ValueError("Số tiền rút phải lớn hơn 0")
        if amount > self.balance:
            raise ValueError("Số dư không đủ")
        self.balance -= amount
        return self.balance


if __name__ == "__main__":
    acc = Account("Alice", 100.0)
    acc.deposit(50)
    acc.withdraw(30)
    print(f"{acc.owner}: {acc.balance}")
