
"""
Модуль пользовательского интерфейса.
"""

from src.database_manager import DBManager


def user_interaction() -> None:
    """
    Запускает текстовый интерфейс взаимодействия с пользователем.
    После выполнения действия возвращает в главное меню.
    """
    db = DBManager()

    while True:
        print("\n===== Главное меню =====")
        print("1 — Компании и количество вакансий")
        print("2 — Все вакансии")
        print("3 — Средняя зарплата")
        print("4 — Вакансии выше средней зарплаты")
        print("5 — Поиск по ключевому слову")
        print("0 — Выйти")

        choice = input("Выберите действие: ")

        if choice == "1":
            companies = db.get_companies_and_vacancies_count()
            for name, count in companies:
                print(f"{name}: {count} вакансий")

        elif choice == "2":
            vacancies = db.get_all_vacancies()
            for company, title, s_from, s_to, url in vacancies:
                print(f"{company} | {title} | {s_from}-{s_to} | {url}")

        elif choice == "3":
            avg_salary = db.get_avg_salary()
            print(f"Средняя зарплата: {avg_salary}")

        elif choice == "4":
            vacancies = db.get_vacancies_with_higher_salary()
            if vacancies:
                for company, title, s_from, s_to, _ in vacancies:
                    print(f"{company} | {title} | {s_from}-{s_to}")
            else:
                print("Нет вакансий с зарплатой выше средней.")

        elif choice == "5":
            keyword = input("Введите ключевое слово: ").strip()
            vacancies = db.get_vacancies_with_keyword(keyword)

            if vacancies:
                for company, title, s_from, s_to, _ in vacancies:
                    print(f"{company} | {title} | {s_from}-{s_to}")
            else:
                print(f"По заданному слову «{keyword}» вакансий не найдено.")

        elif choice == "0":
            print("Выход из программы.")
            db.close()
            break

        else:
            print("Некорректный ввод. Попробуйте снова.")
