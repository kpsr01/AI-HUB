import os
import requests
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

def search_context(original_fragment, reconstructed_text):
    client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))
    
    grounding_tool = types.Tool(
        google_search=types.GoogleSearch()
    )
    
    config = types.GenerateContentConfig(
        tools=[grounding_tool]
    )
    
    prompt = f"""You are "Chronos," an AI research assistant specializing in digital archaeology. Your objective is to find high-quality contextual sources for a reconstructed piece of text.

Analyze the following texts and identify the key slang, abbreviations, or cultural references that a modern reader would not understand. Find authoritative sources (like Wikipedia, dictionary.com, or specific fandom wikis) that explain these terms.

Original Fragment: "{original_fragment}"
Reconstructed Text: "{reconstructed_text}"

Provide explanations and sources for the key terms, slang, and cultural references."""
    
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config=config
    )
    
    urls = []
    if response.candidates[0].grounding_metadata and response.candidates[0].grounding_metadata.grounding_chunks:
        for chunk in response.candidates[0].grounding_metadata.grounding_chunks:
            if chunk.web and chunk.web.uri:
                try:
                    redirect_url = chunk.web.uri
                    head_response = requests.head(redirect_url, allow_redirects=True, timeout=0.1)
                    actual_url = head_response.url
                    if actual_url not in urls:
                        urls.append(actual_url)
                except:
                    pass
    
    return urls