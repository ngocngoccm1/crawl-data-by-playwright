import asyncio
import os

from core.browser_manager import BrowserManager
from core.session import ShopeeSession
from core.navigator import ShopeeNavigator
from core.extractor import ShopeeExtractor

from services.affiliate_service import AffiliateService
from services.storage_service import StorageService

from config.settings import settings


async def main():
    browser = BrowserManager()

    try:
        await browser.start()

        page = await browser.new_page()

        session = ShopeeSession(page)
        await session.ensure_logged_in()

        navigator = ShopeeNavigator(page)

        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        output_path = os.path.join(BASE_DIR, settings.get_output_path())

        os.makedirs(os.path.dirname(output_path), exist_ok=True)

        storage = StorageService(output_path)

        extractor = ShopeeExtractor(page, storage)

        service = AffiliateService(navigator, extractor, storage)

        keywords = ["laptop", "tai nghe", "bàn phím"]

        await service.run(keywords)

        storage.deduplicate()
        storage.save_all()

        print(f"✅ Saved at: {output_path}")

    except Exception as e:
        print(f"Main error: {e}")

    finally:
        await browser.close()


if __name__ == "__main__":
    asyncio.run(main())