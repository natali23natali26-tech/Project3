
"""
Модуль для взаимодействия с API hh.ru.
"""

from typing import List, Dict
import requests


class HHAPI:
    """Класс для получения данных с API hh.ru."""

    BASE_URL: str = "https://api.hh.ru"

    @staticmethod
    def get_company_info(company_id: int) -> Dict:
        """
        Получает информацию о компании.

        :param company_id: ID компании на hh.ru
        :return: Словарь с данными компании
        """
        response = requests.get(f"{HHAPI.BASE_URL}/employers/{company_id}")
        if response.status_code == 200:
            return response.json()
        return {}

    @staticmethod
    def get_vacancies(company_id: int) -> List[Dict]:
        """
        Получает вакансии компании.

        :param company_id: ID компании
        :return: Список вакансий
        """
        response = requests.get(
            f"{HHAPI.BASE_URL}/vacancies",
            params={"employer_id": company_id, "per_page": 100},
        )

        if response.status_code == 200:
            return response.json().get("items", [])
        return []
