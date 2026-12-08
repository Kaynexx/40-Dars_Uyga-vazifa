import os
os.system("cls")
class Student:
    """Talaba ma'lumotlarini private atributlar orqali boshqaradi."""

    MIN_AGE = 18
    MAX_AGE = 30
    MAX_COURSE = 4

    def __init__(self, first_name: str, last_name: str, age: int,
                 student_id: int, course: int):
        self.__first_name = first_name
        self.__last_name = last_name
        self.__age = None
        self.__student_id = student_id
        self.__course = 1

        self.set_age(age)

        if not isinstance(course, int) or not 1 <= course <= self.MAX_COURSE:
            raise ValueError("Kurs 1 dan 4 gacha bo'lishi kerak.")
        self.__course = course

    # Getter methods
    def get_full_name(self) -> str:
        return f"{self.__first_name} {self.__last_name}"

    def get_age(self) -> int:
        return self.__age

    def get_student_id(self) -> int:
        return self.__student_id

    def get_course(self) -> int:
        return self.__course

    # Setter methods
    def set_age(self, age: int) -> None:
        if not isinstance(age, int) or not self.MIN_AGE <= age <= self.MAX_AGE:
            raise ValueError("Yosh 18 dan 30 gacha bo'lishi kerak.")
        self.__age = age

    def set_full_name(self, first_name: str, last_name: str) -> None:
        if not first_name.strip() or not last_name.strip():
            raise ValueError("Ism va familiya bo'sh bo'lmasligi kerak.")
        self.__first_name = first_name.strip()
        self.__last_name = last_name.strip()

    def increase_course(self) -> None:
        if self.__course < self.MAX_COURSE:
            self.__course += 1
            print(f"Kurs oshirildi: {self.__course}")
        else:
            print("Talaba allaqachon 4-kursda.")

    def update_student_id(self, new_id: int) -> None:
        if not isinstance(new_id, int) or new_id <= 0:
            raise ValueError("Student ID musbat butun son bo'lishi kerak.")
        self.__student_id = new_id

    def __str__(self) -> str:
        return (
            f"Student: {self.get_full_name()} | Age: {self.__age} | "
            f"ID: {self.__student_id} | Course: {self.__course}"
        )


if __name__ == "__main__":
    student = Student("Ali", "Valiyev", 20, 1001, 2)
    print(student)

    student.set_age(22)
    student.set_full_name("Bekzod", "Karimov")
    student.increase_course()
    student.update_student_id(2001)
    print("Yangilangan:", student)
