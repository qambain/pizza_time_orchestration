from models import OrderState
from services import OrderService, PaymentService, KitchenService, NotificationService


class OrderOrchestrator:
    """
    Оркестратор управляет повествованием оформления заказа.
    Он последовательно вызывает сервисы и переводит заказ между состояниями.
    """

    def __init__(self):
        self.order_service = OrderService()
        self.payment_service = PaymentService()
        self.kitchen_service = KitchenService()
        self.notification_service = NotificationService()

    def process_order(
        self,
        client_name: str,
        pizza_name: str,
        price: int,
        payment_success: bool = True
    ):
        print("\n=== НАЧАЛО ПОВЕСТВОВАНИЯ: ОФОРМЛЕНИЕ ЗАКАЗА ===")

        order = self.order_service.create_order(client_name, pizza_name, price)

        try:
            order.change_state(OrderState.PAYMENT_PENDING)

            payment_result = self.payment_service.pay_order(
                order=order,
                payment_success=payment_success
            )

            if not payment_result:
                self.order_service.fail_order(order, "Оплата отклонена")
                return order

            order.change_state(OrderState.PAYMENT_APPROVED)

            self.kitchen_service.start_cooking(order)
            self.kitchen_service.finish_cooking(order)

            self.notification_service.send_notification(order)

            self.order_service.complete_order(order)

            print("=== ПОВЕСТВОВАНИЕ УСПЕШНО ЗАВЕРШЕНО ===")
            return order

        except Exception as error:
            self.order_service.fail_order(order, str(error))
            return order
