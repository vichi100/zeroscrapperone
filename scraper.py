import asyncio
from playwright.async_api import async_playwright
from parser import parse_with_schematron

async def intercept_nobroker(city: str, locality: str, headless: bool):
    """
    A Playwright agent that listens for XHR/Fetch API responses,
    and then pipes the cleanly intercepted JSON to our LLM parser.
    """
    print(f"Starting Playwright Agent for {city}, {locality}...")
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=headless)
        context = await browser.new_context()
        page = await context.new_page()

        parsed_properties = []
        capture_done = asyncio.Event()

        async def handle_response(response):
            # Intercept NoBroker's data API
            if "api/v1/property/filter" in response.url and response.status == 200:
                print(f"[Network Intercept] Found API response: {response.url}")
                try:
                    data = await response.json()
                    
                    items = data.get("data", [])
                    if not items and isinstance(data, list):
                        items = data
                    elif not items:
                        items = [data]
                        
                    print(f"Found {len(items)} properties in the payload.")
                    
                    if items:
                        print("Parsing the first property with local LLM...")
                        parsed_result = parse_with_schematron(items[0])
                        parsed_properties.append(parsed_result)
                        capture_done.set()
                except Exception as e:
                    print(f"[Error] Failed to process network response: {e}")

        # Attach network background listener
        page.on("response", handle_response)
        
        print("Navigating to https://www.nobroker.in ...")
        await page.goto("https://www.nobroker.in", timeout=60000)
        
        print("Automatically interacting with the search form...")
        try:
            await page.click("div.nb-switch >> text=Rent", timeout=5000)
            
            city_selector = "#searchCity"
            if await page.is_visible(city_selector):
                await page.click(city_selector)
                await page.click(f".nb-select__menu >> text={city}")
            
            await page.fill("#listPageSearchLocality", locality)
            await asyncio.sleep(2) 
            
            await page.click(".autocomplete-dropdown-container >> div[tabindex='-1']", timeout=5000)
            
            print("Clicking 'Search' button...")
            await page.click("button.prop-search-button")
            
        except Exception as e:
            print(f"Agent warning: Automated UI interactions failed or form changed: {e}")
            print("--> If headless=False, you can manually interact with the browser!")
        
        print("Waiting for network responses...")
        try:
            await asyncio.wait_for(capture_done.wait(), timeout=15.0)
            print("Data captured and parsed successfully.")
        except asyncio.TimeoutError:
            print("Timed out waiting for NoBroker API response... The script will return whatever it gathered.")
            
        await browser.close()
        print("Agent finished and browser closed.")
        return parsed_properties
