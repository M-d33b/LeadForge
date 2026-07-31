from app.sources.mock_source import MockSource
from app.sources.yellow_pages_source import YellowPagesSource


class SearchService:

    def __init__(self):
        # هنغير السطر ده بعد ما نخلص المصدر الحقيقي
        self.source = MockSource()
        # self.source = YellowPagesSource()

    def search(self, query: str):

        companies = self.source.search(query)

        return {
            "query": query,
            "companies": companies
        }