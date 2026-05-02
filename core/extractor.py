import asyncio
import random
from utils.logger import logger


class ShopeeExtractor:
    def __init__(self, page, storage):
        self.page = page
        self.storage = storage

    # =========================
    # SAFE TEXT (FIX LỖI CHÍNH)
    # =========================
    async def safe_get_text(self, locator):
        try:
            if await locator.count() > 0:
                return (await locator.first.inner_text()).strip()
            return ""
        except:
            return ""

    # =========================
    # IMAGE
    # =========================
    async def get_image(self, item):
        try:
            img = item.locator(".ItemCard__image img").first
            await img.wait_for(timeout=3000)

            src = await img.get_attribute("src")

            if not src or "data:image" in src:
                src = await img.get_attribute("data-src")

            return src or ""
        except Exception as e:
            logger.error(f"Image error: {e}")
            return ""

    # =========================
    # MODAL CONTROL
    # =========================
    async def close_modal(self):
        try:
            modal = self.page.locator(".ant-modal-wrap")

            if await modal.is_visible():
                close_btn = self.page.locator(".ant-modal-close")

                if await close_btn.is_visible():
                    await close_btn.click()
                else:
                    await self.page.keyboard.press("Escape")

                await asyncio.sleep(0.8)

        except:
            pass

    # =========================
    # LINK
    # =========================
    async def get_affiliate_link(self):
        try:
            modal = self.page.locator(".ant-modal")
            await modal.wait_for(timeout=5000)

            textarea = modal.locator("textarea")

            for _ in range(10):
                val = await textarea.input_value()

                if val and "shopee.vn" in val:
                    return val

                await asyncio.sleep(0.5)

        except Exception as e:
            logger.error(f"Get link error: {e}")

        return ""

    # =========================
    # WARMUP
    # =========================
    async def warmup_affiliate(self):
        try:
            item = self.page.locator(".ItemCard__container").first
            btn = item.locator(".AffiliateItemCard__getlinkBtn")

            await btn.click()
            await asyncio.sleep(2)

            await self.close_modal()

            logger.info("Warmup done")

        except Exception as e:
            logger.error(f"Warmup error: {e}")

    # =========================
    # MAIN EXTRACT
    # =========================
    async def extract_products(self, keyword, limit=10):
        results = []

        # 🔥 đợi item load (QUAN TRỌNG)
        await self.page.wait_for_selector(".product-offer-item", timeout=10000)
        await asyncio.sleep(random.uniform(1.5, 3.5))

        items = self.page.locator(".product-offer-item")
        count = await items.count()

        for i in range(min(count, limit)):
            item = items.nth(i)

            try:
                name = await self.safe_get_text(item.locator(".ItemCard__name"))
                price = await self.safe_get_text(item.locator(".price"))
                sold = await self.safe_get_text(item.locator(".ItemCardSold__wrap span"))
                commission = await self.safe_get_text(item.locator(".commRate"))

                # 🔥 LINK RÚT GỌN
                link = await self.get_short_link(item)

                image = await self.get_image(item)

                product = {
                    "keyword": keyword,
                    "name": name,
                    "price": price,
                    "sold": sold,
                    "commission": commission,
                    "link": link,
                    "image": image
                }

                results.append(product)

                if self.storage:
                    self.storage.add(product)

                print(f"[{i}] Done")

                await asyncio.sleep(1)  # 🔥 tránh bị block

            except Exception as e:
                print(f"Error item {i}: {e}")

        return results
    
    async def get_short_link(self, item):
        try:
            btn = item.locator(".AffiliateItemCard__getlinkBtn")

            await btn.click()

            # 🔥 chờ modal
            modal = self.page.locator(".ant-modal")
            await modal.wait_for(timeout=5000)

            textarea = modal.locator("textarea")

            # 🔥 đợi link xuất hiện
            for _ in range(10):
                val = await textarea.input_value()
                if val and "shopee.vn" in val:
                    await self.close_modal()
                    return val

                await asyncio.sleep(0.5)

            await self.close_modal()
            return ""

        except Exception as e:
            logger.error(f"Short link error: {e}")
            return ""