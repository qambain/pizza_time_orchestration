from dataclasses import dataclass
from enum import Enum


class OrderState(Enum):
    CREATED = "CREATED"
    PAYMENT_PENDING = "PAYMENT_PENDING"
    PAYMENT_APPROVED = "PAYMENT_APPROVED"
    COOKING = "COOKING"
    READY = "READY"
    NOTIFIED = "NOTIFIED"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"


@dataclass
class Order:
    order_id: int
    client_name: str
    pizza_name: str
    price: int
    state: OrderState = OrderState.CREATED

    def change_state(self, new_state: OrderState) -> None:
        print(f"Состояние заказа №{self.order_id}: {self.state.value} -> {new_state.value}")
        self.state = new_state
