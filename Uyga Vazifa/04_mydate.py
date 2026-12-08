import os
os.system("cls")
from datetime import date, timedelta


class MyDate:
    """Sanani validatsiya qiladi va sana ustida amallar bajaradi."""

    MONTHS = [
        "Yanvar", "Fevral", "Mart", "Aprel",
        "May", "Iyun", "Iyul", "Avgust",
        "Sentabr", "Oktabr", "Noyabr", "Dekabr"
    ]

    DAYS_IN_MONTHS = [
        31, 28, 31, 30, 31, 30,
        31, 31, 30, 31, 30, 31
    ]

    def __init__(self, day: int, month: int, year: int):
        self.__day = 1
        self.__month = 1
        self.__year = 1
        self.setDate(day, month, year)

    @staticmethod
    def isLeapYear(year: int) -> bool:
        return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)

    @classmethod
    def getDaysInMonth(cls, month: int, year: int) -> int:
        if month == 2 and cls.isLeapYear(year):
            return 29
        return cls.DAYS_IN_MONTHS[month - 1]

    @classmethod
    def isValidDate(cls, day: int, month: int, year: int) -> bool:
        if not all(isinstance(value, int) for value in (day, month, year)):
            return False
        if not 1 <= year <= 9999 or not 1 <= month <= 12:
            return False
        return 1 <= day <= cls.getDaysInMonth(month, year)

    def setDate(self, day: int, month: int, year: int) -> None:
        if not self.isValidDate(day, month, year):
            raise ValueError("Noto'g'ri sana kiritildi!")
        self.__day = day
        self.__month = month
        self.__year = year

    def nextDay(self):
        current = date(self.__year, self.__month, self.__day)
        if current == date.max:
            raise ValueError("9999-yildan keyingi sana mavjud emas.")
        result = current + timedelta(days=1)
        self.setDate(result.day, result.month, result.year)
        return self

    def previousDay(self):
        current = date(self.__year, self.__month, self.__day)
        if current == date.min:
            raise ValueError("1-yildan oldingi sana mavjud emas.")
        result = current - timedelta(days=1)
        self.setDate(result.day, result.month, result.year)
        return self

    def nextMonth(self):
        if self.__month == 12:
            if self.__year == 9999:
                raise ValueError("9999-yildan keyingi yil mavjud emas.")
            month, year = 1, self.__year + 1
        else:
            month, year = self.__month + 1, self.__year
        day = min(self.__day, self.getDaysInMonth(month, year))
        self.setDate(day, month, year)
        return self

    def previousMonth(self):
        if self.__month == 1:
            if self.__year == 1:
                raise ValueError("1-yildan oldingi yil mavjud emas.")
            month, year = 12, self.__year - 1
        else:
            month, year = self.__month - 1, self.__year
        day = min(self.__day, self.getDaysInMonth(month, year))
        self.setDate(day, month, year)
        return self

    def nextYear(self):
        if self.__year == 9999:
            raise ValueError("9999-yildan keyingi yil mavjud emas.")
        year = self.__year + 1
        day = min(self.__day, self.getDaysInMonth(self.__month, year))
        self.setDate(day, self.__month, year)
        return self

    def previousYear(self):
        if self.__year == 1:
            raise ValueError("1-yildan oldingi yil mavjud emas.")
        year = self.__year - 1
        day = min(self.__day, self.getDaysInMonth(self.__month, year))
        self.setDate(day, self.__month, year)
        return self

    def __str__(self) -> str:
        month_name = self.MONTHS[self.__month - 1]
        return f"{self.__day:02d}-{month_name} {self.__year} yil"


if __name__ == "__main__":
    # Test 1-8: to'g'ri sanalar
    tests = [
        ("Oddiy sana", (15, 6, 2023), "nextDay"),
        ("Oy oxiri", (30, 4, 2023), "nextDay"),
        ("Yil oxiri", (31, 12, 2023), "nextDay"),
        ("Oy boshi", (1, 5, 2023), "previousDay"),
        ("Kabisa yili", (28, 2, 2024), "nextDay"),
        ("29-fevral", (29, 2, 2024), "nextDay"),
        ("Kabisa bo'lmagan yil", (28, 2, 2023), "nextDay"),
        ("Yil boshiga qaytish", (1, 1, 2023), "previousDay")
    ]

    for title, values, method in tests:
        sana = MyDate(*values)
        getattr(sana, method)()
        print(f"{title}: {sana}")

    # Test 9-11: noto'g'ri sanalar
    invalid_tests = [
        ("Noto'g'ri yil", (15, 6, 10000)),
        ("Noto'g'ri oy", (15, 13, 2023)),
        ("Noto'g'ri kun", (32, 5, 2023))
    ]

    for title, values in invalid_tests:
        try:
            MyDate(*values)
        except ValueError as error:
            print(f"{title}: {error}")

    # Test 12-13: setDate()
    sana = MyDate(15, 6, 2023)
    sana.setDate(5, 7, 2023)
    print("Sana yangilandi:", sana)

    try:
        sana.setDate(31, 4, 2023)
    except ValueError as error:
        print("Xato sana:", error)

    # Qo'shimcha metodlar
    sana = MyDate(31, 1, 2023)
    sana.nextMonth()
    print("Keyingi oy:", sana)

    sana = MyDate(1, 1, 2023)
    sana.previousMonth()
    print("Oldingi oy:", sana)

    sana = MyDate(15, 6, 2023)
    sana.nextYear()
    print("Keyingi yil:", sana)
    sana.previousYear()
    print("Oldingi yil:", sana)
