from playwright.async_api import async_playwright
from config.settings import settings
from utils.logger import logger

class BrowserManager:
    def __init__(self):
        self.playwright = None
        self.context = None

    async def start(self):
        # ✅ QUAN TRỌNG: phải có dòng này
        self.playwright = await async_playwright().start()

        # ✅ kiểm tra
        if self.playwright is None:
            raise Exception("Playwright failed to start")

        self.context = await self.playwright.chromium.launch_persistent_context(
            user_data_dir=settings.PROFILE_PATH,
            headless=False,
            channel="chrome",
            args=[
                "--start-maximized",
                "--disable-blink-features=AutomationControlled"
            ]
        )

        logger.info("Browser started")

    async def new_page(self):
        return await self.context.new_page()

    async def close(self):
        if self.context:
            await self.context.close()

        if self.playwright:
            await self.playwright.stop()

        logger.info("Browser closed")