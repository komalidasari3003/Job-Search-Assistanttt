import sys
import asyncio

# ✅ Set the Windows selector loop policy BEFORE importing Playwright
if sys.platform.startswith("win"):
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

from playwright.sync_api import sync_playwright


def main():
    print("Python:", sys.version)
    print("Executable:", sys.executable)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://www.google.com")
        print("Page title:", page.title())
        browser.close()


if __name__ == "__main__":
    main()
