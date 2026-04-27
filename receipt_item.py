class ReceiptItem:
    COPECKS_PER_RUBLE = 100
    MINIMAL_PRICE_COPECKS = 1
    MINIMAL_QUANTITY = 1
    MINIMAL_AMOUNT = 0

    def __init__(self, name: str, price_copecks: int, quantity: int):
        if not name or not name.strip():
            print("Ошибка: Название товара не может быть пустым")
            return

        if price_copecks < self.MINIMAL_PRICE_COPECKS:
            print("Ошибка: Цена должна быть положительной")
            return

        if quantity < self.MINIMAL_QUANTITY:
            print("Ошибка: Количество должно быть положительным")
            return

        self.__name = name.strip()
        self.__price_copecks = price_copecks
        self.__quantity = quantity

        price_rub = self.__price_copecks / self.COPECKS_PER_RUBLE
        print(f"Позиция '{self.__name}' создана. Цена: {price_rub:.2f} руб., Количество: {self.__quantity}")

    def increase_quantity(self, amount: int):
        if amount <= MINIMAL_AMOUNT:
            print("Ошибка: Количество для увеличения должно быть положительным")
            return

        self.__quantity += amount
        print(f"Количество товара '{self.__name}' увеличено на {amount}. Теперь: {self.__quantity}")

    def get_total_cost_rub(self) -> float:
        total_copecks = self.__price_copecks * self.__quantity
        total_rub = total_copecks / self.COPECKS_PER_RUBLE

        print(f"Стоимость позиции '{self.__name}': {total_rub:.2f} руб.")

        return total_rub

    def get_total_cost_copecks(self) -> int:
        return self.__price_copecks * self.__quantity

    def get_price_per_unit_rub(self) -> float:
        return self.__price_copecks / self.COPECKS_PER_RUBLE

    def get_price_per_unit_copecks(self) -> int:
        return self.__price_copecks

    def get_quantity(self) -> int:
        return self.__quantity

    def get_name(self) -> str:
        return self.__name