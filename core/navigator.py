import asyncio
import random
from config.settings import settings


class ShopeeNavigator:
    def __init__(self, page):
        self.page = page

    async def random_delay(self):
        await asyncio.sleep(random.uniform(settings.MIN_DELAY, settings.MAX_DELAY))

    async def safe_goto(self, url, retry=3):
        for i in range(retry):
            try:
                await self.page.goto(url, wait_until="domcontentloaded")
                return True
            except Exception as e:
                print(f"Goto retry {i}: {e}")
                await asyncio.sleep(2)
        return False

    async def search_product(self, keyword):
        # 🔥 dùng safe_goto thay vì goto trực tiếp
        await self.safe_goto("https://affiliate.shopee.vn/offer/product_offer")
        

        await self.random_delay()

        search_box = self.page.locator("input").first
        await search_box.wait_for()

        await search_box.fill("")
        await search_box.fill(keyword)
        await search_box.press("Enter")

        await self.random_delay()