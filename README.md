# Employees

Проєкт для лабораторної роботи №7: робота з файлами, CSV, XLSX, серіалізація та аналіз даних у Python.

## Структура

- `generate_employees_csv.py` - генерує `employees.csv` на 500 співробітників через Faker.
- `create_employees_xlsx.py` - створює `employees.xlsx` із 5 аркушами: `all`, `younger_18`, `18-45`, `45-70`, `older_70`.
- `analyze_employees.py` - читає CSV, рахує статистику та створює діаграми.
- `requirements.txt` - залежності проєкту.

## Запуск

У завданні ім'я віртуального оточення має бути прізвищем студента. Заміни `Прізвище` на своє прізвище латиницею або кирилицею, як просить викладач.

```powershell
python -m venv Прізвище
.\Прізвище\Scripts\activate
pip install -r requirements.txt
python generate_employees_csv.py
python create_employees_xlsx.py
python analyze_employees.py
pip freeze > requirements.txt
```

## Вікові категорії

У програмах використано такі межі без перетинів:

- `younger_18`: менше 18 років
- `18-45`: від 18 до 45 років включно
- `45-70`: від 46 до 70 років включно
- `older_70`: понад 70 років

## Очікувані результати

Після запуску всіх програм у папці з'являться:

- `employees.csv`
- `employees.xlsx`
- `gender_chart.png`
- `age_categories_chart.png`
- `gender_by_age_category_chart.png`

Для звіту потрібно зробити скріншоти VS Code, запуску програм у активованому віртуальному середовищі та отриманих діаграм.
