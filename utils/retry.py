import asyncio
from functools import wraps
from config.settings import settings

def retry_async():
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            for attempt in range(settings.RETRY_COUNT):
                try:
                    return await func(*args, **kwargs)
                except Exception as e:
                    if attempt == settings.RETRY_COUNT - 1:
                        raise e
                    await asyncio.sleep(2)
        return wrapper
    return decorator