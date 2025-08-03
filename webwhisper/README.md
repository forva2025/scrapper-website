# WebWhisper

WebWhisper is a full-stack web application that uses DeepSeek to help extract, interpret, and organize the content of any given webpage, using only a user-provided URL.

## Features

- **Simple UI**: A clean and simple user interface built with TailwindCSS.
- **Web Scraping**: Scrapes the content of a given URL using BeautifulSoup.
- **AI-Powered Analysis**: Uses the DeepSeek model via the Hugging Face Inference API to analyze the scraped content.
- **Structured Output**: Displays the analyzed content in a structured format, including:
    - Page Title
    - Headings (H1 to H6)
    - Paragraphs
    - Images
    - Links
    - AI-generated Summary

## Project Structure

```
webwhisper/
├── backend/
│   ├── .env                # Stores API keys
│   ├── main.py             # FastAPI backend
│   └── requirements.txt    # Python dependencies
└── frontend/
    └── index.html          # Frontend HTML, CSS, and JavaScript
```

## Setup and Installation

### 1. Prerequisites

- Python 3.7+
- A Hugging Face account and API Key.

### 2. Clone the Repository

(Or download the files)

### 3. Set up the Backend

- **Create a virtual environment:**
  ```bash
  python -m venv venv
  source venv/bin/activate  # On Windows use `venv\Scripts\activate`
  ```

- **Install dependencies:**
  ```bash
  pip install -r backend/requirements.txt
  ```

- **Set your API Key:**
  - Open the `backend/.env` file and add your Hugging Face API key:
    ```
    HUGGING_FACE_API_KEY="your_hugging_face_api_key_here"
    ```

### 4. Run the Application

- **Start the backend server:**
  - Navigate to the `webwhisper/backend` directory.
  - Run the following command:
    ```bash
    uvicorn main:app --reload
    ```
  - The server will be running at `http://127.0.0.1:8000`.

- **Open the frontend:**
  - Open the `frontend/index.html` file in your web browser.

## How to Use

1.  Open the `frontend/index.html` file in your browser.
2.  Enter a valid URL in the input box.
3.  Click the "Analyze" button.
4.  The application will display the analyzed content of the webpage.
