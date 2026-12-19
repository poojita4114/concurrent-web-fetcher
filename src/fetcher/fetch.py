
import asyncio
import time

import aiohttp
from bs4 import BeautifulSoup

from fetcher.models import Page, PageStatus
from fetcher.config import FetchConfig


async def fetch_page(
    session: aiohttp.ClientSession,
    url: str,
) -> Page:
    try:
        async with session.get(url) as response:
            html = await response.text()

            soup = BeautifulSoup(html, "html.parser")
            title = soup.title.string.strip() if soup.title and soup.title.string else "No title"

            return Page(
                url=url,
                content=title,
                status=PageStatus(
                    success=response.status == 200,
                    status_code=response.status,
                    error=None if response.status == 200 else f"HTTP {response.status}",
                ),
            )

    except Exception as error:
        return Page(
            url=url,
            content="",
            status=PageStatus(
                success=False,
                status_code=None,
                error=str(error),
            ),
        )


async def fetch_all(urls: list[str], config: FetchConfig) -> list[Page]:
    timeout = aiohttp.ClientTimeout(total=config.timeout)

    async with aiohttp.ClientSession(timeout=timeout) as session:
        tasks = [fetch_page(session, url) for url in urls]
        return await asyncio.gather(*tasks)


def main():
    urls = [
        "https://example.com",
        "https://httpbin.org/html",
        "https://www.python.org",
    ]

    config = FetchConfig()

    start_time = time.perf_counter()

    results = asyncio.run(fetch_all(urls, config))

    elapsed = time.perf_counter() - start_time

    for page in results:
        print(f"\nURL: {page.url}")
        print(f"Title: {page.content}")
        print(f"Success: {page.status.success}")
        print(f"Status code: {page.status.status_code}")
        print(f"Error: {page.status.error}")

    print(f"\nTotal execution time: {elapsed:.2f} seconds")


if __name__ == "__main__":
    main()
