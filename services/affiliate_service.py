from utils.logger import logger


class AffiliateService:
    def __init__(self, navigator, extractor, storage):
        self.navigator = navigator
        self.extractor = extractor
        self.storage = storage

    async def run(self, keywords):
        for kw in keywords:
            try:
                logger.info(f"Searching: {kw}")

                await self.navigator.search_product(kw)

                await self.extractor.warmup_affiliate()

                await self.extractor.extract_products(keyword=kw, limit=10)

                logger.info(f"Done: {kw}")

            except Exception as e:
                logger.error(f"Error with {kw}: {e}")