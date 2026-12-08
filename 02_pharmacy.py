import os
os.system("cls")
class Pharmacy:
    """Dorixona dorilari, ombori va savdo balansini boshqaradi."""

    def __init__(self, pharmacy_name: str, pharmacy_address: str):
        self.medicines = {}
        self.__cash_balance = 0.0
        self.__pharmacy_name = pharmacy_name
        self.__pharmacy_address = pharmacy_address

    def get_medicines_info(self) -> str:
        if not self.medicines:
            return "Dorixonada hozircha dori mavjud emas."

        lines = ["Dorixonada mavjud dorilar:"]
        for medicine, info in self.medicines.items():
            lines.append(
                f"- {medicine}: {info['price']:.0f} so'm, "
                f"{info['quantity']} dona"
            )
        return "\n".join(lines)

    def add_medicine(self, medicine: str, price: float, quantity: int) -> None:
        medicine = medicine.strip()
        if not medicine:
            raise ValueError("Dori nomi bo'sh bo'lmasligi kerak.")
        if price <= 0 or quantity <= 0:
            raise ValueError("Narx va miqdor musbat bo'lishi kerak.")

        if medicine in self.medicines:
            self.medicines[medicine]["quantity"] += quantity
            self.medicines[medicine]["price"] = float(price)
        else:
            self.medicines[medicine] = {
                "price": float(price),
                "quantity": int(quantity)
            }
        print(f"{quantity} dona {medicine} dorisi qo'shildi.")

    def remove_medicine(self, medicine: str) -> bool:
        if medicine not in self.medicines:
            print(f"{medicine} dorisi topilmadi.")
            return False
        del self.medicines[medicine]
        print(f"{medicine} dorisi o'chirildi.")
        return True

    def add_money(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Pul miqdori musbat bo'lishi kerak.")
        self.__cash_balance += amount
        print(f"Joriy balans: {self.__cash_balance:.0f} so'm")

    def sell_medicine(self, medicine: str, quantity: int) -> bool:
        if quantity <= 0:
            print("Miqdor musbat bo'lishi kerak.")
            return False
        if medicine not in self.medicines:
            print(f"{medicine} dorisi mavjud emas.")
            return False

        info = self.medicines[medicine]
        if info["quantity"] < quantity:
            print("Omborda yetarli dori mavjud emas.")
            return False

        total = info["price"] * quantity
        info["quantity"] -= quantity
        self.__cash_balance += total
        print(
            f"{quantity} dona {medicine} sotildi. Jami: {total:.0f} so'm. "
            f"Balans: {self.__cash_balance:.0f} so'm"
        )
        return True

    def update_medicine_price(self, medicine: str, new_price: float) -> bool:
        if medicine not in self.medicines:
            print(f"{medicine} dorisi topilmadi.")
            return False
        if new_price <= 0:
            print("Yangi narx musbat bo'lishi kerak.")
            return False
        self.medicines[medicine]["price"] = float(new_price)
        print(f"{medicine} yangi narxi: {new_price:.0f} so'm")
        return True

    def check_medicine_stock(self, medicine: str) -> int:
        return self.medicines.get(medicine, {}).get("quantity", 0)

    def total_medicines_value(self) -> float:
        return sum(
            item["price"] * item["quantity"]
            for item in self.medicines.values()
        )

    def __str__(self) -> str:
        return (
            f"Pharmacy: {self.__pharmacy_name} | "
            f"Address: {self.__pharmacy_address} | "
            f"Cash balance: {self.__cash_balance:.0f} so'm"
        )


if __name__ == "__main__":
    dorixona = Pharmacy("Shifokor Dorixonasi", "Toshkent, O'zbekiston")
    dorixona.add_medicine("Paracetamol", 2000, 50)
    dorixona.add_medicine("Ibuprofen", 3000, 30)

    print(dorixona.get_medicines_info())
    dorixona.sell_medicine("Paracetamol", 10)
    dorixona.update_medicine_price("Paracetamol", 2500)
    print("Paracetamol qoldig'i:", dorixona.check_medicine_stock("Paracetamol"))
    print(f"Jami dorilar qiymati: {dorixona.total_medicines_value():.0f} so'm")
    print(dorixona)
