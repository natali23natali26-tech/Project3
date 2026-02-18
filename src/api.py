import requests
from typing import Any


class HHApi:
    """Класс для работы с публичным API hh.ru."""

    BASE_URL = "https://api.hh.ru/"

    def get_employer(self, employer_id: int) -> dict[str, Any]:
        """Получает данные о работодателе."""
        response = requests.get(f"{self.BASE_URL}employers/{employer_id}")
        response.raise_for_status()
        return response.json()

    def get_vacancies(self, employer_id: int) -> list[dict[str, Any]]:
        """Получает вакансии работодателя."""
        response = requests.get(
            f"{self.BASE_URL}vacancies",
            params={"employer_id": employer_id, "per_page": 100},
        )
        response.raise_for_status()
        return response.json()["items"]
