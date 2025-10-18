# Project Chronos: The AI Archeologist

## Student Information
**Name:** Konduru Pranav Suhas Reddy  
**ID:** SE23UCSE093

## Project Description
Project Chronos is a Python command-line application that reconstructs obscure digital text fragments from early internet culture using the Google Gemini API. The application analyzes incomplete text from old forums, chat logs, and websites, expands slang and abbreviations, and automatically searches the web for relevant contextual sources to help modern readers understand the original intent.

### Three-Stage AI Pipeline:
1. **Text Reconstruction** - Uses Gemini to identify and expand slang, abbreviations, and cultural references into coherent, modern English
2. **Web Search with Grounding** - Leverages Gemini's Google Search grounding feature to find authoritative web sources explaining the context
3. **Intelligent URL Curation** - Uses Gemini to analyze and select the 3-5 most relevant URLs from all discovered sources

## Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/kpsr01/AI-HUB.git
cd AI-HUB
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Set Up API Key
1. Obtain a Google Gemini API key from [Google AI Studio]
2. Create a `.env` file in the project root directory:
```
GEMINI_API_KEY=your_api_key_here
```

**Note:** The `.env` file is automatically loaded by the application using `python-dotenv`.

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
AI-HUB/
├── main.py              # Main application entry point and report formatter
├── reconstructor.py     # Text reconstruction using Gemini AI
├── searcher.py          # Web search with Google Search grounding
├── url_sort.py          # Intelligent URL curation and filtering
├── requirements.txt     # Python dependencies
├── README.md            # Project documentation
└── .gitignore           # Git ignore rules (protects .env from being committed)
```

## How It Works

### 1. Text Reconstruction (`reconstructor.py`)
The application sends the fragmented text to Google Gemini 2.5 Flash with a specialized prompt. Acting as "Chronos," the AI:
- Identifies all slang, abbreviations, and cultural references
- Contextualizes them within early internet culture (1990-2009)
- Reconstructs the fragment into a coherent, modern English sentence

### 2. Web Search with Grounding (`searcher.py`)
Using Gemini's **Google Search grounding** feature, the application:
- Automatically performs real-time Google searches based on the reconstructed text
- Retrieves URLs from the grounding metadata (sources Gemini actually used)
- Follows redirect URLs to extract clean, final destination URLs
- Returns all unique URLs found by the search grounding

### 3. Intelligent URL Curation (`url_sort.py`)
The application makes a final Gemini call to analyze all discovered URLs and:
- Select only the 3-5 most essential sources
- Prioritize authoritative sources (Wikipedia, major dictionaries, fandom wikis)
- Ensure holistic relevance (broad context over single-word definitions)
- Eliminate redundant URLs covering the same information

### 4. Report Generation (`main.py`)
The main script orchestrates the pipeline and formats the output into a comprehensive "Reconstruction Report" with:
- The original fragmented text
- The AI-reconstructed version
- A curated list of 3-5 contextual source URLs

## Technical Implementation

### API Strategy
- **Model:** Google Gemini 2.5 Flash
- **SDK:** `google-genai` 
- **Approach:** Sequential API calls for reliability
- **Grounding:** Uses Google Search grounding tool for real-time web data



## Requirements

- Python 3.7 or higher
- Google Gemini API key
- Active internet connection
- Dependencies:
  - `google-genai` - Google Gemini API SDK
  - `python-dotenv` - Environment variable management
  - `requests` - HTTP library for URL resolution
