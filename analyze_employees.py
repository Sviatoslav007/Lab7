import csv
import sys
from collections import Counter
from datetime import date, datetime

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd


sys.stdout.reconfigure(encoding="utf-8")

CSV_FILE = "employees.csv"

REQUIRED_COLUMNS = [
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
            missing_columns = set(REQUIRED_COLUMNS) - set(reader.fieldnames or [])
            if missing_columns:
                raise ValueError(
                    "У CSV відсутні колонки: " + ", ".join(sorted(missing_columns))
                )
            rows = list(reader)
        print("Ok")
        return rows
    except FileNotFoundError:
        print(f"Помилка: файл {CSV_FILE} не знайдено.")
        return None
    except OSError as error:
        print(f"Помилка відкриття CSV файлу: {error}")
        return None
    except Exception as error:
        print(f"Проблема при читанні CSV файлу: {error}")
        return None


def save_bar_chart(data, title, xlabel, ylabel, filename):
    labels = list(data.keys())
    values = list(data.values())

    plt.figure(figsize=(8, 5))
    bars = plt.bar(labels, values, color=["#4C78A8", "#F58518", "#54A24B", "#E45756"])
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.grid(axis="y", alpha=0.25)

    for bar in bars:
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            height,
            str(int(height)),
            ha="center",
            va="bottom",
        )

    plt.tight_layout()
    plt.savefig(filename, dpi=150)
    plt.close()


def save_grouped_chart(dataframe, filename):
    table = pd.crosstab(dataframe["Вікова категорія"], dataframe["Стать"])
    table = table.reindex(["younger_18", "18-45", "45-70", "older_70"], fill_value=0)

    ax = table.plot(kind="bar", figsize=(9, 5), color=["#4C78A8", "#F58518"])
    ax.set_title("Кількість співробітників за статтю у вікових категоріях")
    ax.set_xlabel("Вікова категорія")
    ax.set_ylabel("Кількість")
    ax.grid(axis="y", alpha=0.25)

    for container in ax.containers:
        ax.bar_label(container)

    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(filename, dpi=150)
    plt.close()


def print_counter(title, counter):
    print(title)
    for key, value in counter.items():
        print(f"{key}: {value}")
    print()


def main():
    rows = read_employees()
    if rows is None:
        return

    prepared_rows = []
    for row in rows:
        birth_date = datetime.strptime(row["Дата народження"], "%Y-%m-%d").date()
        age = calculate_age(birth_date)
        row["Вік"] = age
        row["Вікова категорія"] = get_age_category(age)
        prepared_rows.append(row)

    dataframe = pd.DataFrame(prepared_rows)

    gender_counts = Counter(dataframe["Стать"])
    age_counts = Counter(dataframe["Вікова категорія"])
    ordered_age_counts = {
        category: age_counts.get(category, 0)
        for category in ["younger_18", "18-45", "45-70", "older_70"]
    }

    print_counter("Кількість співробітників за статтю:", gender_counts)
    print_counter("Кількість співробітників за віковими категоріями:", ordered_age_counts)

    print("Кількість співробітників жіночої та чоловічої статі кожної вікової категорії:")
    print(pd.crosstab(dataframe["Вікова категорія"], dataframe["Стать"]))

    save_bar_chart(
        gender_counts,
        "Співробітники за статтю",
        "Стать",
        "Кількість",
        "gender_chart.png",
    )
    save_bar_chart(
        ordered_age_counts,
        "Співробітники за віковими категоріями",
        "Вікова категорія",
        "Кількість",
        "age_categories_chart.png",
    )
    save_grouped_chart(dataframe, "gender_by_age_category_chart.png")

    print("Діаграми збережено у файли:")
    print("gender_chart.png")
    print("age_categories_chart.png")
    print("gender_by_age_category_chart.png")


if __name__ == "__main__":
    main()
