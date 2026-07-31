from app.models.company import Company
from app.sources.base_source import BaseSource


class MockSource(BaseSource):

    def search(self, query: str) -> list[Company]:

        return [
            Company(
                name="ABC Restaurant",
                website="https://abc.com",
                phone="+201000000000",
                email="info@abc.com",
                address="Cairo"
            ),
            Company(
                name="XYZ Restaurant",
                website="https://xyz.com",
                phone="+201111111111",
                email="contact@xyz.com",
                address="Giza"
            )
        ]