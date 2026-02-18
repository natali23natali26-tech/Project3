import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
from src.config import get_db_config


def create_database(db_name: str) -> None:
    """Создаёт базу данных."""
    config = get_db_config()
    conn = psycopg2.connect(
        dbname="postgres",
        user=config["user"],
        password=config["password"],
        host=config["host"],
        port=config["port"],
    )
    conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
    cursor = conn.cursor()

    cursor.execute(f"CREATE DATABASE {db_name};")

    cursor.close()
    conn.close()


def create_tables() -> None:
    """Создаёт таблицы employers и vacancies."""
    config = get_db_config()
    conn = psycopg2.connect(**config)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employers (
            employer_id SERIAL PRIMARY KEY,
            hh_id INT UNIQUE NOT NULL,
            name VARCHAR(255) NOT NULL
        );
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS vacancies (
            vacancy_id SERIAL PRIMARY KEY,
            employer_id INT REFERENCES employers(employer_id),
            name VARCHAR(255) NOT NULL,
            salary_from INT,
            salary_to INT,
            url TEXT
        );
    """)

    conn.commit()
    cursor.close()
    conn.close()
