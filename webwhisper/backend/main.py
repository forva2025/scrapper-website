import os
import json
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()
HUGGING_FACE_API_KEY = os.getenv("HUGGING_FACE_API_KEY")
API_URL = "https://api-inference.huggingface.co/models/deepseek-ai/deepseek-coder-33b-instruct"

app = FastAPI()

# CORS middleware to allow requests from the frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

class URLRequest(BaseModel):
    url: str

def query_deepseek(html_content: str):
    headers = {"Authorization": f"Bearer {HUGGING_FACE_API_KEY}"}
    prompt = f"""
    Analyze the following HTML content and extract the information into a structured JSON format. The JSON object should have the following keys: "title", "headings", "paragraphs", "images", "links", and "summary".

    - "title": The main title of the page.
    - "headings": An object containing lists of all h1, h2, h3, h4, h5, and h6 tags.
    - "paragraphs": A list of the most important paragraphs, grouped logically.
    - "images": A list of objects, where each object has "src" and "alt" keys for each image.
    - "links": A list of objects, where each object has "text" and "href" keys for each link.
    - "summary": A concise summary of the page's content.

    HTML Content:
    {html_content}
    """

    payload = {
        "inputs": prompt,
        "parameters": {
            "max_new_tokens": 2048,
            "return_full_text": False,
        }
    }

    try:
        response = requests.post(API_URL, headers=headers, json=payload, timeout=120)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=f"Error querying DeepSeek API: {e}")


@app.get("/")
def read_root():
    return {"message": "Welcome to WebWhisper"}

@app.post("/analyze")
def analyze_url(request: URLRequest):
    try:
        response = requests.get(request.url, timeout=10)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=400, detail=f"Error fetching URL: {e}")

    soup = BeautifulSoup(response.content, "html.parser")

    # Let's try to get a structured response from DeepSeek
    # We will pass the body of the html, to keep it smaller
    html_body = str(soup.body)

    deepseek_response = query_deepseek(html_body)

    # The response from the model is a list containing a dict with the generated text.
    if deepseek_response and isinstance(deepseek_response, list) and "generated_text" in deepseek_response[0]:
        generated_text = deepseek_response[0]["generated_text"]
        try:
            # The model should return a JSON string, so we parse it.
            # I'll add cleaning to remove markdown backticks if they exist
            cleaned_json_string = generated_text.strip().replace('```json', '').replace('```', '')
            analysis_result = json.loads(cleaned_json_string)
            return analysis_result
        except json.JSONDecodeError:
            raise HTTPException(status_code=500, detail="Failed to parse JSON from DeepSeek response.")

    raise HTTPException(status_code=500, detail="Invalid response from DeepSeek API.")
