
import psycopg2
from typing import Any
from src.config import get_db_config


class DBManager:
    """Класс для работы с БД PostgreSQL."""

    def __init__(self) -> None:
        self.config = get_db_config()

    def _execute(self, query: str, params: tuple | None = None) -> list[Any]:
        """Выполняет SQL-запрос."""
        with psycopg2.connect(**self.config) as conn:
            with conn.cursor() as cursor:
                cursor.execute(query, params)
                return cursor.fetchall()

    def get_companies_and_vacancies_count(self) -> list[tuple]:
        """Получает список компаний и количество вакансий."""
        query = """
            SELECT e.name, COUNT(v.vacancy_id)
            FROM employers e
            LEFT JOIN vacancies v ON e.employer_id = v.employer_id
            GROUP BY e.name;
        """
        return self._execute(query)

    def get_all_vacancies(self) -> list[tuple]:
        """Получает список всех вакансий."""
        query = """
            SELECT e.name, v.name, v.salary_from, v.salary_to, v.url
            FROM vacancies v
            JOIN employers e ON v.employer_id = e.employer_id;
        """
        return self._execute(query)

    def get_avg_salary(self) -> float:
        """Получает среднюю зарплату."""
        query = """
            SELECT AVG((salary_from + salary_to)/2)
            FROM vacancies
            WHERE salary_from IS NOT NULL AND salary_to IS NOT NULL;
        """
        return self._execute(query)[0][0]

    def get_vacancies_with_higher_salary(self) -> list[tuple]:
        """Получает вакансии с зарплатой выше средней."""
        query = """
            SELECT name, salary_from, salary_to
            FROM vacancies
            WHERE (salary_from + salary_to)/2 > (
                SELECT AVG((salary_from + salary_to)/2)
                FROM vacancies
                WHERE salary_from IS NOT NULL AND salary_to IS NOT NULL
            );
        """
        return self._execute(query)

    def get_vacancies_with_keyword(self, keyword: str) -> list[tuple]:
        """Получает вакансии по ключевому слову."""
        query = """
            SELECT name, salary_from, salary_to
            FROM vacancies
            WHERE name ILIKE %s;
        """
        return self._execute(query, (f"%{keyword}%",))
