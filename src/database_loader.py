
import psycopg2
from src.api import HHApi
from src.config import get_db_config


EMPLOYERS = [
    3529,     # Сбер
    1740,     # Яндекс
    78638,    # Тинькофф
    2180,     # VK
    80,       # Альфа-Банк
    4934,     # Ростелеком
    15478,    # МТС
    907345,   # Ozon
    1057,     # Газпром нефть
    3127,     # Лаборатория Касперского
]


def load_data() -> None:
    """Загружает работодателей и вакансии в БД."""
    config = get_db_config()
    api = HHApi()

    with psycopg2.connect(**config) as conn:
        with conn.cursor() as cursor:

            for employer_hh_id in EMPLOYERS:
                employer_data = api.get_employer(employer_hh_id)

                cursor.execute(
                    """
                    INSERT INTO employers (hh_id, name)
                    VALUES (%s, %s)
                    ON CONFLICT (hh_id) DO NOTHING
                    RETURNING employer_id;
                    """,
                    (employer_hh_id, employer_data["name"]),
                )

                employer_id = cursor.fetchone()

                if not employer_id:
                    cursor.execute(
                        "SELECT employer_id FROM employers WHERE hh_id=%s",
                        (employer_hh_id,),
                    )
                    employer_id = cursor.fetchone()

                employer_id = employer_id[0]

                vacancies = api.get_vacancies(employer_hh_id)

                for vac in vacancies:
                    salary_from = (
                        vac["salary"]["from"]
                        if vac["salary"] and vac["salary"]["from"]
                        else None
                    )
                    salary_to = (
                        vac["salary"]["to"]
                        if vac["salary"] and vac["salary"]["to"]
                        else None
                    )

                    cursor.execute(
                        """
                        INSERT INTO vacancies
                        (employer_id, name, salary_from, salary_to, url)
                        VALUES (%s, %s, %s, %s, %s)
                        """,
                        (
                            employer_id,
                            vac["name"],
                            salary_from,
                            salary_to,
                            vac["alternate_url"],
                        ),
                    )

        conn.commit()
