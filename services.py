from models import Order, OrderState


class OrderService:
    def __init__(self):
        self.orders = {}
        self.next_order_id = 1

    def create_order(self, client_name: str, pizza_name: str, price: int) -> Order:
        order = Order(
            order_id=self.next_order_id,
            client_name=client_name,
            pizza_name=pizza_name,
            price=price
        )
        self.orders[order.order_id] = order
        self.next_order_id += 1

        print(f"Order Service: создан заказ №{order.order_id} для клиента {client_name}")
        return order

    def complete_order(self, order: Order) -> bool:
        order.change_state(OrderState.COMPLETED)
        print(f"Order Service: заказ №{order.order_id} завершен")
        return True

    def fail_order(self, order: Order, reason: str) -> bool:
        order.change_state(OrderState.FAILED)
        print(f"Order Service: заказ №{order.order_id} завершен с ошибкой. Причина: {reason}")
        return True


class PaymentService:
    def pay_order(self, order: Order, payment_success: bool = True) -> bool:
        print(f"Payment Service: попытка оплаты заказа №{order.order_id} на сумму {order.price} руб.")

        if payment_success:
            print("Payment Service: оплата подтверждена")
            return True

        print("Payment Service: оплата отклонена")
        return False


class KitchenService:
    def start_cooking(self, order: Order) -> bool:
        order.change_state(OrderState.COOKING)
        print(f"Kitchen Service: заказ №{order.order_id} начал готовиться")
        return True

    def finish_cooking(self, order: Order) -> bool:
        order.change_state(OrderState.READY)
        print(f"Kitchen Service: заказ №{order.order_id} готов")
        return True


class NotificationService:
    def send_notification(self, order: Order) -> bool:
        print(
            f"Notification Service: клиент {order.client_name} уведомлен. "
            f"Заказ №{order.order_id} готов к выдаче."
        )
        order.change_state(OrderState.NOTIFIED)
        return True
