
"""
Главный модуль проекта.
"""

from src.api import HHAPI
from src.database_create import create_database, create_tables
from src.database_manager import DBManager
from src.user_interface import user_interaction


COMPANY_IDS = [3529, 1740, 78638, 2180, 80, 4934, 15478, 907345, 1057, 3127]


def populate_db() -> None:
    """Заполняет БД данными с hh.ru."""
    create_database()
    create_tables()

    db = DBManager()

    try:
        for company_id in COMPANY_IDS:
            company_info = HHAPI.get_company_info(company_id)
            if not company_info:
                continue

            with db.conn.cursor() as cur:
                cur.execute("""
                    INSERT INTO employers (hh_id, name, url)
                    VALUES (%s, %s, %s)
                    ON CONFLICT (hh_id) DO NOTHING
                    RETURNING id;
                """, (
                    company_id,
                    company_info.get("name"),
                    company_info.get("alternate_url"),
                ))

                result = cur.fetchone()

                if result:
                    employer_db_id = result[0]
                else:
                    cur.execute(
                        "SELECT id FROM employers WHERE hh_id = %s;",
                        (company_id,),
                    )
                    employer_db_id = cur.fetchone()[0]

            vacancies = HHAPI.get_vacancies(company_id)

            for vacancy in vacancies:
                salary = vacancy.get("salary") or {}
                salary_from = salary.get("from")
                salary_to = salary.get("to")

                with db.conn.cursor() as cur:
                    cur.execute("""
                        INSERT INTO vacancies
                        (employer_id, title, salary_from, salary_to, url)
                        VALUES (%s, %s, %s, %s, %s);
                    """, (
                        employer_db_id,
                        vacancy.get("name"),
                        salary_from,
                        salary_to,
                        vacancy.get("alternate_url"),
                    ))

        db.conn.commit()
        print("База данных успешно заполнена.")

    except Exception as e:
        print(f"Ошибка: {e}")
        db.conn.rollback()

    finally:
        db.close()


if __name__ == "__main__":
    populate_db()
    user_interaction()
