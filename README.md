# Project Chronos: The AI Archeologist

## Student Information
**Name:** Konduru Pranav Suhas Reddy 
**ID:** SE23UCSE093

## Project Description
Project Chronos is a Python command-line application that reconstructs obscure digital text fragments from early internet culture using the Google Gemini API. The application analyzes incomplete text from old forums, chat logs, and websites, expands slang and abbreviations, and automatically searches for relevant contextual sources to help modern readers understand the original intent.
It uses Gemini API for 3 calls:
  1) Identify all keywords, analyze and reconstruct the fragment.
  2) Search online for references based on reconstructed text and original fragment
  3) Analyze all the URLs visited and output the top 3-5 relevant URLs to the recontruction context.

## Setup Instructions

### 1. Clone the Repository
```bash
git clone [your-repository-url]
cd ai-hub
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Set Up API Key
1. Obtain a Google Gemini API key from [Google AI Studio]
2. Set the API key as an environment variable:

**Windows (PowerShell):**
```powershell
$env:GEMINI_API_KEY="your_api_key_here"
```

**Windows (Command Prompt):**
```cmd
set GEMINI_API_KEY=your_api_key_here
```

**Linux/Mac:**
```bash
export GEMINI_API_KEY="your_api_key_here"
```

Alternatively, you can create a `.env` file in the project root and load it using `python-dotenv`.

## Usage Guide

Run the application with a fragmented text as a command-line argument:

```bash
python main.py "your fragmented text here"
```

### Example Usage

```bash
python main.py "smh at the top 8 drama. ppl need to chill. g2g, ttyl."
```

### Example Output

```
--- RECONSTRUCTION REPORT ---

[Original Fragment]
> "smh at the top 8 drama. ppl need to chill. g2g, ttyl."

[AI-Reconstructed Text]
> "Shaking my head at the drama surrounding the 'Top 8' friends list on MySpace. People need to relax. I have got to go, talk to you later."

[Contextual Sources]
* https://en.wikipedia.org/wiki/Myspace#Features
* https://www.dictionary.com/e/slang/smh/
* https://en.wikipedia.org/wiki/List_of_Internet_Relay_Chat_commands
```

## Project Structure

```
ai-hub/
├── main.py              # Main application entry point
├── reconstructor.py     # Text reconstruction module
├── searcher.py          # Contextual source search module
├── requirements.txt     # Python dependencies
├── README.md            # Project documentation
└── .env.example         # Example environment variables file
```

## How It Works

1. **Text Reconstruction:** The application sends the fragmented text to Google Gemini with a specialized prompt that instructs it to act as "Chronos," an AI digital archeologist. The model reconstructs the text by expanding slang and abbreviations.

2. **Context Search:** Using the reconstructed text, the application makes a second API call to Gemini to identify and retrieve 3-5 authoritative URLs that explain the slang, cultural references, and context.

3. **Report Generation:** The application formats the original fragment, reconstructed text, and contextual sources into a comprehensive "Reconstruction Report" displayed in the console.

## Requirements

- Python 3.7 or higher
- Google Gemini API key
- Internet connection

## Notes

- The application uses the `gemini-2.5-flash` model for text generation and searching with google search (grounded)
- API calls are made sequentially for reliability
- Maximum of 5 URLs are retrieved for contextual sources
- No virtual environment is required for basic usage
