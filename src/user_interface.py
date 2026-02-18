from src.database_manager import DBManager


def user_interaction() -> None:
    """Функция взаимодействия с пользователем."""
    db = DBManager()

    print("1 — Компании и количество вакансий")
    print("2 — Все вакансии")
    print("3 — Средняя зарплата")
    print("4 — Вакансии выше средней зарплаты")
    print("5 — Поиск по ключевому слову")

    choice = input("Выберите действие: ")

    if choice == "1":
        for name, count in db.get_companies_and_vacancies_count():
            print(f"{name}: {count} вакансий")

    elif choice == "2":
        for row in db.get_all_vacancies():
            print(f"{row[0]} | {row[1]} | {row[2]}-{row[3]} | {row[4]}")

    elif choice == "3":
        print(f"Средняя зарплата: {db.get_avg_salary()}")

    elif choice == "4":
        for row in db.get_vacancies_with_higher_salary():
            print(f"{row[0]} | {row[1]}-{row[2]}")

    elif choice == "5":
        keyword = input("Введите слово: ")
        for row in db.get_vacancies_with_keyword(keyword):
            print(f"{row[0]} | {row[1]}-{row[2]}")
