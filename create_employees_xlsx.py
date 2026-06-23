import csv
import sys
from datetime import date, datetime

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter


sys.stdout.reconfigure(encoding="utf-8")

CSV_FILE = "employees.csv"
XLSX_FILE = "employees.xlsx"

SOURCE_COLUMNS = [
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

CATEGORY_COLUMNS = SOURCE_COLUMNS + ["Вік"]


def calculate_age(birth_date):
    today = date.today()
    age = today.year - birth_date.year
    if (today.month, today.day) < (birth_date.month, birth_date.day):
        age -= 1
    return age


def get_age_category(age):
    if age < 18:
        return "younger_18"
    if age <= 45:
        return "18-45"
    if age <= 70:
        return "45-70"
    return "older_70"


def read_employees():
    try:
        with open(CSV_FILE, "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)
            missing_columns = set(SOURCE_COLUMNS) - set(reader.fieldnames or [])
            if missing_columns:
                raise ValueError(
                    "У CSV відсутні колонки: " + ", ".join(sorted(missing_columns))
                )
            return list(reader)
    except FileNotFoundError:
        print(f"Помилка: файл {CSV_FILE} не знайдено.")
        return None
    except OSError as error:
        print(f"Помилка відкриття CSV файлу: {error}")
        return None
    except Exception as error:
        print(f"Проблема при читанні CSV файлу: {error}")
        return None


def add_sheet_data(sheet, rows, columns):
    sheet.append(columns)

    for row in rows:
        sheet.append([row.get(column, "") for column in columns])

    header_fill = PatternFill("solid", fgColor="D9EAF7")
    for cell in sheet[1]:
        cell.font = Font(bold=True)
        cell.fill = header_fill

    for column_cells in sheet.columns:
        max_length = max(len(str(cell.value or "")) for cell in column_cells)
        width = min(max(max_length + 2, 12), 35)
        sheet.column_dimensions[get_column_letter(column_cells[0].column)].width = width

    sheet.freeze_panes = "A2"


def main():
    employees = read_employees()
    if employees is None:
        return

    prepared = []
    categories = {
        "younger_18": [],
        "18-45": [],
        "45-70": [],
        "older_70": [],
    }

    try:
        for employee in employees:
            birth_date = datetime.strptime(employee["Дата народження"], "%Y-%m-%d").date()
            age = calculate_age(birth_date)
            employee_with_age = dict(employee)
            employee_with_age["Вік"] = age
            prepared.append(employee_with_age)
            categories[get_age_category(age)].append(employee_with_age)
    except Exception as error:
        print(f"Проблема при обробці дат у CSV файлі: {error}")
        return

    try:
        workbook = Workbook()
        all_sheet = workbook.active
        all_sheet.title = "all"
        add_sheet_data(all_sheet, prepared, SOURCE_COLUMNS)

        for sheet_name, rows in categories.items():
            sheet = workbook.create_sheet(sheet_name)
            add_sheet_data(sheet, rows, CATEGORY_COLUMNS)

        workbook.save(XLSX_FILE)
        print("Ok")
    except Exception as error:
        print(f"Неможливо створити XLSX файл: {error}")


if __name__ == "__main__":
    main()
