
"""
Модуль управления базой данных.
"""

from typing import List, Tuple, cast
import psycopg2
from config import DB_CONFIG


class DBManager:
    """
    Класс для выполнения SQL-запросов к базе данных.
    """
    def __init__(self) -> None:
        """
        Инициализация соединения с БД.
        """
        self.conn = psycopg2.connect(**DB_CONFIG)

    def get_companies_and_vacancies_count(self) -> List[Tuple[str, int]]:
        """
        Возвращает список компаний и количество их вакансий.

        :return: Список кортежей (название компании, количество вакансий)
        """
        with self.conn.cursor() as cur:
            cur.execute("""
                SELECT e.name, COUNT(v.id)
                FROM employers e
                LEFT JOIN vacancies v ON e.id = v.employer_id
                GROUP BY e.name;
            """)
            result = cur.fetchall()

        return cast(List[Tuple[str, int]], result)

    def get_all_vacancies(self) -> List[Tuple[
        str,
        str,
        int | None,
        int | None,
        str
    ]]:
        """
        Возвращает список всех вакансий.

        :return: Список кортежей
        (компания, вакансия, salary_from, salary_to, ссылка)
        """
        with self.conn.cursor() as cur:
            cur.execute("""
                SELECT e.name, v.title, v.salary_from, v.salary_to, v.url
                FROM vacancies v
                JOIN employers e ON v.employer_id = e.id;
            """)
            result = cur.fetchall()

        return cast(
            List[Tuple[str, str, int | None, int | None, str]],
            result
        )

    def get_avg_salary(self) -> int:
        """
        Возвращает среднюю зарплату по вакансиям,
        округлённую до целого числа.
        """
        with self.conn.cursor() as cur:
            cur.execute("""
                SELECT AVG((salary_from + salary_to) / 2)
                FROM vacancies;
            """)
            result = cur.fetchone()
        if result and result[0] is not None:
            return round(float(result[0]))

        return 0

    def get_vacancies_with_higher_salary(
        self
    ) -> List[Tuple[str, str, int | None, int | None, str]]:
        """
        Возвращает вакансии с зарплатой выше средней.
        """
        avg_salary = self.get_avg_salary()

        with self.conn.cursor() as cur:
            cur.execute("""
                SELECT e.name, v.title, v.salary_from, v.salary_to, v.url
                FROM vacancies v
                JOIN employers e ON v.employer_id = e.id
                WHERE (salary_from + salary_to) / 2 > %s;
            """, (avg_salary,))
            result = cur.fetchall()

        return cast(
            List[Tuple[str, str, int | None, int | None, str]],
            result
        )

    def get_vacancies_with_keyword(
        self, keyword: str
    ) -> List[Tuple[str, str, int | None, int | None, str]]:
        """
        Возвращает вакансии по ключевому слову в названии.

        :param keyword: Ключевое слово
        """
        with self.conn.cursor() as cur:
            cur.execute("""
                SELECT e.name, v.title, v.salary_from, v.salary_to, v.url
                FROM vacancies v
                JOIN employers e ON v.employer_id = e.id
                WHERE LOWER(v.title) LIKE LOWER(%s);
            """, (f"%{keyword}%",))
            result = cur.fetchall()

        return cast(
            List[Tuple[str, str, int | None, int | None, str]],
            result
        )

    def close(self) -> None:
        """
        Закрывает соединение с базой данных.
        """
        self.conn.close()
