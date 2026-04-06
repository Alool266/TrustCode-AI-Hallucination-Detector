"""
TrustCode Final Test - Browse and capture research on AI code hallucination metrics
"""
import asyncio
from playwright.async_api import async_playwright

async def main():
    chrome_path = r"C:\Users\lx\.cache\puppeteer\chrome\win64-147.0.7727.50\chrome-win64\chrome.exe"
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(
            headless=True,
            executable_path=chrome_path
        )
        page = await browser.new_page()
        
        # Navigate to a relevant research article on AI code quality
        url = "https://arxiv.org/abs/2307.07107"
        await page.goto(url, wait_until="networkidle", timeout=60000)
        
        # Take screenshot
        await page.screenshot(path="final_verification.png", full_page=True)
        print(f"Screenshot saved as final_verification.png")
        
        # Get page content summary
        title = await page.title()
        print(f"Page title: {title}")
        
        # Extract abstract or key content
        abstract = await page.evaluate("""() => {
            const abstractEl = document.querySelector('blockquote.abstract') || 
                               document.querySelector('.abstract') ||
                               document.querySelector('p');
            return abstractEl ? abstractEl.textContent.substring(0, 500) : 'No abstract found';
        }""")
        print(f"\nKey findings summary:\n{abstract}")
        
        await browser.close()

asyncio.run(main())
