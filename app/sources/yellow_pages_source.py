import requests
from bs4 import BeautifulSoup
from app.models.company import Company
from app.scraper.base_scraper import BaseScraper


class YellowPagesSource(BaseScraper):

  def search(self, query: str) -> list[Company]:
    # 1. تجهيز الرابط بناءً على كلمة البحث
    url = f"https://www.yellowpages.com/search?search_terms={query}"

    # 2. الهيدرز الكاملة عشان نخدع الموقع ونخليه يفتكرنا متصفح حقيقي ونقفل الـ 403
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
            " (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        ),
        "Accept": (
            "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8"
        ),
        "Accept-Language": "en-US,en;q=0.9",
        "Accept-Encoding": "gzip, deflate, br",
        "Connection": "keep-alive",
    }

    # 3. إرسال الطلب مع الهيدرز
    response = requests.get(url, headers=headers)
    print(f"Status Code: {response.status_code}")

    # 4. تحليل الصفحة لو الـ Status Code طلع 200 OK
    if response.status_code == 200:
      soup = BeautifulSoup(response.text, "html.parser")

      # هنا هتبدأ تكتب الكود الخاص باستخراج عناصر الشركات من الـ soup
      # وتخزينها في لستة من كلاس Company لاحقاً

    return []