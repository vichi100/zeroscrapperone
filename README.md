#  Auto-Scraper API

An AI-driven real estate scraping engine utilizing Playwright for background network interception and a local Ollama LLM (`Schematron:3B`) for clean, structured data extraction.

## Features
- **Network Interception**: Silently captures  API JSON responses in the background.
- **AI Parsing**: Forwards the unstructured network data to local `Schematron:3B` via Ollama to cleanly map it to your precise database schema.
- **FastAPI Backend**: Provides a simple, high-performance API endpoint to trigger scraping dynamically.

## Prerequisites
Before you run the server, ensure you have the following installed:
1. [Ollama](https://ollama.ai/) with `Inference/Schematron:3B` installed and running.
2. Python dependencies (`playwright`, `ollama`, `fastapi`, `uvicorn`, `pydantic`).

```bash
# Run the setup script to install all dependencies and browsers
bash setup.sh
```

## Running the Server

To start the scraping server locally, open your terminal in this directory and run:

```bash
python3 main.py
```
*Alternatively, you can run:* `uvicorn main:app --reload`

The server will start on **http://0.0.0.0:8000**.

---

## API Usage

### 1. Interactive Docs
Once the server is running, simply navigate to **http://localhost:8000/docs** in your browser to test the API via FastAPI's interactive Swagger UI.

### 2. cURL Example
You can trigger the Playwright AI agent from another terminal window using the `/scrape/nobroker` endpoint:

```bash
curl -X 'POST' \
  'http://localhost:8000/scrape/nobroker' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "city": "Mumbai",
  "locality": "Khar West",
  "headless": true
}'
```

*Note: Set `"headless": false` in your request body if you want to visibly watch the Chromium browser during the automation process!*

---

## File Structure
- **`main.py`**: The FastAPI server entry point.
- **`scraper.py`**: The Playwright agent that automates the browser and intercepts the API network payload.
- **`parser.py`**: Sends the intercepted data block into the `Schematron` local LLM for strict schema mapping.
- **`models.py`**: Pydantic models & JSON schemas defining the target extraction fields.
