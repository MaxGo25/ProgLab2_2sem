from dataclasses import dataclass
from datetime import datetime
import uuid

@dataclass
class ExpiryDate:
    expiration_date: datetime
    production_date: datetime

class Item:    
    def __init__(self, name: str, price: float, expiry: ExpiryDate):
        self.id = str(uuid.uuid4())[:8]
        self.name = name
        self.price = price
        self.expiry = expiry

    @property
    def price(self) -> float:
        return self._price

    @price.setter
    def price(self, value: float):
        if value < 0:
            raise ValueError("Ціна товару не може бути від'ємною!")
        self._price = value

    @property
    def name(self) -> str:
        return self._name
    
    @name.setter
    def name(self, value: str):
        if len(value) < 2:
            raise ValueError("Введіть справжню назву товару!")
        self._name = value

if __name__ == "__main__":
    print("--- Система складського обліку ---")
    
    try:
        item_name = input("Введіть назву товару: ")
        item_price = float(input("Введіть ціну товару: "))
        
        my_dates = ExpiryDate(
            expiration_date = datetime(2026, 12, 3),
            production_date = datetime.now()
        )
        my_item = Item(name = item_name, price = item_price, expiry = my_dates)
        
        print(f"\nТовар [{my_item.id}] успішно створено!")
        print(f"Назва: {my_item.name}")
        print(f"Ціна: {my_item.price} грн")
        print(f"Придатний до: {my_item.expiry.expiration_date.date()}")

        print("\n--- Внутрішній стан об'єкта ---")
        print(vars(my_item))
        
        print("\nСпроба змінити ціну на -10...")
        my_item.price = -10
        
    except ValueError as e:
        print(f"Помилка: {e}")
    except Exception as e:
        print(f"Виникла непередбачувана помилка: {e}")

        