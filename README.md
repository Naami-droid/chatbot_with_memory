# AI Chatbot Project

This project implements a professional AI chatbot using FastAPI for the backend API and Streamlit for the user interface. It leverages xAI for generating responses.

## Features

*   **FastAPI Backend:** Provides a `/chat` endpoint for AI interactions.
*   **Streamlit UI:** An interactive web interface for chatting with the AI.
*   **xAI Integration:** Utilizes xAI for intelligent response generation.

## Setup and Installation

### Prerequisites

*   Python 3.12 or higher
*   `uv` package manager (recommended)

### Installation

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/your-username/ai-chatbot-project.git
    cd ai-chatbot-project
    ```

2.  **Install dependencies using `uv`:**

    ```bash
    uv pip install -r requirements.txt
    ```
    (Note: A `requirements.txt` file is not present, but `uv` can install from `pyproject.toml` or individual packages. This will be adjusted if `requirements.txt` is not created.)

3.  **Create a `.env` file:**

    Create a file named `.env` in the root directory of the project and add your xAI API key:

    ```
    XAI_API_KEY="your_xai_api_key_here"
    ```

### Running the Application

1.  **Start the FastAPI backend:**

    ```bash
    uvicorn src.main:app --reload
    ```

2.  **Start the Streamlit UI:**

    In a separate terminal, navigate to the project root and run:

    ```bash
    streamlit run src/ui.py
    ```

    The Streamlit application will open in your web browser.