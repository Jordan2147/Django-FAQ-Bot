# Django Assistant ChatApp 🤖

A simple Streamlit-powered chatbot that answers your Django questions using OpenAI's GPT-3.5-turbo model.

## Features

- Ask any Django-related question and get instant answers.
- Conversation history is displayed for reference.
- Download your chat transcript as a text file.

## Setup

1. **Clone this repository**  
   Place `ChatApp.py` in your workspace.

2. **Install dependencies**
   ```sh
   pip install streamlit openai


3. **Set your OpenAI API key
    Get your API key from OpenAI and set it as an environment variable:

    On Windows:
        set OPENAI_API_KEY=your_openai_api_key

    On macOS/Linux:
        export OPENAI_API_KEY=your_openai_api_key
4. Run the app:
    streamlit run ChatApp.py


Usage:

- Enter your Django question in the input box.
- Click Get Answer to receive a response.
- View previous questions and answers in the Conversation History.
- Download the full transcript with the Download Transcript button.
- File Structure
- ChatApp.py: Main Streamlit application.

License
This project is for educational purposes.