import uvicorn
from fastapi import FastAPI, HTTPException
from models import ScrapeRequest
from scraper import intercept_nobroker

app = FastAPI(title="NoBroker Scraper Agent API")

@app.post("/scrape/nobroker")
async def trigger_nobroker_scraper(req: ScrapeRequest):
    """
    API Endpoint to dynamically trigger the Playwright AI agent.
    Receives JSON body: {"city": "Mumbai", "locality": "Khar West", "headless": true}
    """
    try:
        results = await intercept_nobroker(city=req.city, locality=req.locality, headless=req.headless)
        return {"status": "success", "extracted_properties": results}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "ok", "message": "Scraper API is running."}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
