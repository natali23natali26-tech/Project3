
"""
Модуль создания базы данных и таблиц.
"""

import psycopg2
from config import DB_CONFIG


def create_database() -> None:
    """Создаёт базу данных, если она не существует."""
    conn = psycopg2.connect(
        host=DB_CONFIG["host"],
        port=DB_CONFIG["port"],
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"],
    )
    conn.autocommit = True
    cur = conn.cursor()

    cur.execute(
        "SELECT 1 FROM pg_database WHERE datname = %s;",
        (DB_CONFIG["database"],),
    )
    exists = cur.fetchone()

    if not exists:
        cur.execute(
            f"CREATE DATABASE {DB_CONFIG['database']} WITH ENCODING 'UTF8';"
        )

    conn.close()


def create_tables() -> None:
    """Создаёт таблицы employers и vacancies."""
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS employers (
            id SERIAL PRIMARY KEY,
            hh_id INTEGER UNIQUE NOT NULL,
            name VARCHAR(255) NOT NULL,
            url VARCHAR(255)
        );
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS vacancies (
            id SERIAL PRIMARY KEY,
            employer_id INTEGER NOT NULL,
            title VARCHAR(255) NOT NULL,
            salary_from INTEGER,
            salary_to INTEGER,
            url VARCHAR(255),
            FOREIGN KEY (employer_id)
                REFERENCES employers(id)
                ON DELETE CASCADE
        );
    """)

    conn.commit()
    conn.close()
