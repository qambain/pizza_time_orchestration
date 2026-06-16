from orchestrator import OrderOrchestrator


def main():
    orchestrator = OrderOrchestrator()

    print("Успешный сценарий:")
    successful_order = orchestrator.process_order(
        client_name="Артем",
        pizza_name="Пепперони",
        price=650,
        payment_success=True
    )
    print(f"Итоговый статус заказа: {successful_order.state.value}")

    print("\n" + "-" * 60)

    print("\nСценарий с ошибкой оплаты:")
    failed_order = orchestrator.process_order(
        client_name="Иван",
        pizza_name="Маргарита",
        price=500,
        payment_success=False
    )
    print(f"Итоговый статус заказа: {failed_order.state.value}")


if __name__ == "__main__":
    main()
