from utils.logger import logger


class ShopeeSession:
    def __init__(self, page):
        self.page = page

    async def ensure_logged_in(self):
        await self.page.goto("https://affiliate.shopee.vn/offer/product_offer")

        await self.wait_if_blocked()

        logger.info("Session OK")

    async def wait_if_blocked(self):
        url = self.page.url

        if "login" in url or "verify" in url or "captcha" in url:
            print("\n🚨 Bị Shopee chặn!")
            print("👉 Hãy login / captcha thủ công")
            input("👉 Xong thì nhấn ENTER...")

            print("✅ Tiếp tục...\n")