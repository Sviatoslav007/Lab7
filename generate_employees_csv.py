import csv
import random
import sys
from datetime import date

from faker import Faker


sys.stdout.reconfigure(encoding="utf-8")

CSV_FILE = "employees.csv"
EMPLOYEE_COUNT = 500
MALE_COUNT = int(EMPLOYEE_COUNT * 0.60)
FEMALE_COUNT = EMPLOYEE_COUNT - MALE_COUNT

FIELDNAMES = [
    "Прізвище",
    "Ім'я",
    "По батькові",
    "Стать",
    "Дата народження",
    "Посада",
    "Місто проживання",
    "Адреса проживання",
    "Телефон",
    "Email",
]

MALE_PATRONYMICS = [
    "Олександрович",
    "Андрійович",
    "Богданович",
    "Васильович",
    "Вікторович",
    "Володимирович",
    "Дмитрович",
    "Євгенович",
    "Іванович",
    "Ігорович",
    "Миколайович",
    "Олегович",
    "Павлович",
    "Петрович",
    "Романович",
    "Сергійович",
    "Степанович",
    "Тарасович",
    "Юрійович",
    "Ярославович",
]

FEMALE_PATRONYMICS = [
    "Олександрівна",
    "Андріївна",
    "Богданівна",
    "Василівна",
    "Вікторівна",
    "Володимирівна",
    "Дмитрівна",
    "Євгенівна",
    "Іванівна",
    "Ігорівна",
    "Миколаївна",
    "Олегівна",
    "Павлівна",
    "Петрівна",
    "Романівна",
    "Сергіївна",
    "Степанівна",
    "Тарасівна",
    "Юріївна",
    "Ярославівна",
]

POSITIONS = [
    "Бухгалтер",
    "Менеджер з продажу",
    "Інженер",
    "Системний адміністратор",
    "Аналітик даних",
    "Фахівець з кадрів",
    "Юрист",
    "Маркетолог",
    "Оператор call-центру",
    "Керівник відділу",
    "Економіст",
    "Логіст",
    "Програміст",
    "Тестувальник програмного забезпечення",
    "Дизайнер",
    "Адміністратор офісу",
    "Консультант",
    "Фінансовий аналітик",
    "Спеціаліст із закупівель",
    "Архіваріус",
]


def call_faker(fake, method_name, fallback):
    method = getattr(fake, method_name, None)
    if method is None:
        return fallback()
    return method()


def make_email(first_name, last_name, index):
    local = f"{first_name}.{last_name}.{index}".lower()
    replacements = {
        "а": "a",
        "б": "b",
        "в": "v",
        "г": "h",
        "ґ": "g",
        "д": "d",
        "е": "e",
        "є": "ie",
        "ж": "zh",
        "з": "z",
        "и": "y",
        "і": "i",
        "ї": "i",
        "й": "i",
        "к": "k",
        "л": "l",
        "м": "m",
        "н": "n",
        "о": "o",
        "п": "p",
        "р": "r",
        "с": "s",
        "т": "t",
        "у": "u",
        "ф": "f",
        "х": "kh",
        "ц": "ts",
        "ч": "ch",
        "ш": "sh",
        "щ": "shch",
        "ь": "",
        "ю": "iu",
        "я": "ia",
        "'": "",
        " ": ".",
        "-": ".",
    }
    transliterated = "".join(replacements.get(char, char) for char in local)
    return f"{transliterated}@example.com"


def generate_employee(fake, gender, index):
    if gender == "чоловіча":
        first_name = call_faker(fake, "first_name_male", fake.first_name)
        last_name = call_faker(fake, "last_name_male", fake.last_name)
        patronymic = random.choice(MALE_PATRONYMICS)
    else:
        first_name = call_faker(fake, "first_name_female", fake.first_name)
        last_name = call_faker(fake, "last_name_female", fake.last_name)
        patronymic = random.choice(FEMALE_PATRONYMICS)

    birth_date = fake.date_between_dates(
        date_start=date(1946, 1, 1),
        date_end=date(2011, 12, 31),
    )

    return {
        "Прізвище": last_name,
        "Ім'я": first_name,
        "По батькові": patronymic,
        "Стать": gender,
        "Дата народження": birth_date.strftime("%Y-%m-%d"),
        "Посада": random.choice(POSITIONS),
        "Місто проживання": fake.city(),
        "Адреса проживання": fake.address().replace("\n", ", "),
        "Телефон": fake.phone_number(),
        "Email": make_email(first_name, last_name, index),
    }


def main():
    fake = Faker(locale="uk_UA")
    Faker.seed(7)
    random.seed(7)

    genders = ["чоловіча"] * MALE_COUNT + ["жіноча"] * FEMALE_COUNT
    random.shuffle(genders)

    employees = [
        generate_employee(fake, gender, index)
        for index, gender in enumerate(genders, start=1)
    ]

    with open(CSV_FILE, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(employees)

    print(f"Ok. Створено файл {CSV_FILE} із {len(employees)} записами.")


if __name__ == "__main__":
    main()
