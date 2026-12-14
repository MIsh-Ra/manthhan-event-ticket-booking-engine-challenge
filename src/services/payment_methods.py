import time
from abc import ABC, abstractmethod
from dataclasses import dataclass

from ..exceptions import PaymentError


@dataclass
class PaymentResult:
    success: bool
    transaction_id: str
    message: str = ""


class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount: float) -> PaymentResult:
        ...

    @abstractmethod
    def refund(self, transaction_id: str) -> bool:
        ...


class CardPayment(PaymentMethod):
    def __init__(self, card_number: str, expiry_month: int, expiry_year: int, cvv: str):
        self.card_number = card_number
        self.expiry_month = expiry_month
        self.expiry_year = expiry_year
        self.cvv = cvv

    def pay(self, amount: float) -> PaymentResult:
        if amount <= 0:
            raise PaymentError("amount must be positive")
        if not (self.card_number.isdigit() and len(self.card_number) == 16):
            raise PaymentError("invalid card number")
        if not (self.cvv.isdigit() and len(self.cvv) == 3):
            raise PaymentError("invalid cvv")

        now = time.localtime()
        if (self.expiry_year, self.expiry_month) < (now.tm_year, now.tm_mon):
            raise PaymentError("card is expired")

        return PaymentResult(success=True, transaction_id=f"card_{int(time.time() * 1000)}")

    def refund(self, transaction_id: str) -> bool:
        if not transaction_id:
            raise PaymentError("invalid transaction id")
        return True


class UPIPayment(PaymentMethod):
    """UPI (Unified Payments Interface) payment method.

    TODO(candidate): implement this the same way CardPayment is implemented.

    Rules:
    - `vpa` must look like a UPI id: "<handle>@<bank>", e.g. "alice@oksbi".
      Reject anything that doesn't match this shape by raising PaymentError.
    - `pay(amount)` should reject amount <= 0 the same way CardPayment does.
    - On success, return a PaymentResult with success=True and a unique
      transaction_id (any unique string is fine).
    - `refund(transaction_id)` should raise PaymentError for a falsy
      transaction_id, and otherwise return True.
    """
    



    pass



    def __init__(self, vpa: str):
        self.vpa = vpa

    def pay(self, amount: float) -> PaymentResult:
        raise NotImplementedError("implement UPIPayment.pay")

    def refund(self, transaction_id: str) -> bool:
        raise NotImplementedError("implement UPIPayment.refund")


class NetBankingPayment(PaymentMethod):
    """Net banking payment method.

    TODO(candidate): implement this the same way CardPayment is implemented.

    Rules:
    - `bank_code` must be one of KNOWN_BANKS. Reject anything else by
      raising PaymentError.
    - `pay(amount)` should reject amount <= 0 the same way CardPayment does.
    - On success, return a PaymentResult with success=True and a unique
      transaction_id (any unique string is fine).
    - `refund(transaction_id)` should raise PaymentError for a falsy
      transaction_id, and otherwise return True.
    """

    KNOWN_BANKS = {"HDFC", "SBI", "ICICI", "AXIS"}

    def __init__(self, bank_code: str):
        self.bank_code = bank_code

    def pay(self, amount: float) -> PaymentResult:
        raise NotImplementedError("implement NetBankingPayment.pay")

    def refund(self, transaction_id: str) -> bool:
        raise NotImplementedError("implement NetBankingPayment.refund")
