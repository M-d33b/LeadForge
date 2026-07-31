import requests


class BaseScraper:

    def __init__(self):
        self.session = requests.Session()

        self.session.headers.update({
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/138.0.0.0 Safari/537.36"
            ),
            "Accept-Language": "en-US,en;q=0.9"
        })

    def get_page(self, url: str):

        try:
            response = self.session.get(
                url,
                timeout=10
            )

            response.raise_for_status()

            return response.text

        except requests.RequestException as e:
            print(f"Request Error: {e}")
            return None