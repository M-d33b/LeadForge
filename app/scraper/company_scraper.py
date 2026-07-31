from app.scraper.base_scraper import BaseScraper
from app.models.company import Company


class CompanyScraper(BaseScraper):

    BASE_URL = ""

    def search(self, query: str) -> list[Company]:
        raise NotImplementedError("search() must be implemented")