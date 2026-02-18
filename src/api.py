import requests
from typing import Any


class HHApi:
    """Работа с публичным API hh.ru."""

    BASE_URL = "https://api.hh.ru/"

    def get_employer(self, employer_id: int) -> dict[str, Any]:
        """Получает информацию о работодателе."""
        response = requests.get(f"{self.BASE_URL}employers/{employer_id}")
        response.raise_for_status()
        return response.json()

    def get_vacancies(self, employer_id: int) -> list[dict[str, Any]]:
        """Получает все вакансии работодателя (с учетом пагинации)."""
        vacancies: list[dict[str, Any]] = []
        page = 0

        while True:
            response = requests.get(
                f"{self.BASE_URL}vacancies",
                params={
                    "employer_id": employer_id,
                    "per_page": 100,
                    "page": page,
                },
            )
            response.raise_for_status()
            data = response.json()

            vacancies.extend(data["items"])

            if page >= data["pages"] - 1:
                break

            page += 1

        return vacancies

