import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

def sort_urls(original_fragment, reconstructed_text, urls):
    client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))
    
    list_of_urls = "\n".join(urls)
    
    prompt = f"""You are "Chronos," an AI research curator. Your task is to analyze a list of URLs and select the 3-5 most essential sources that provide the best overall context for a given piece of internet text.

Your selection criteria are:
1.  **Holistic Relevance:** The URL should explain the broader context, not just a single word.
2.  **Authoritativeness:** Prefer stable, primary sources like Wikipedia or major dictionaries.
3.  **Efficiency:** Do not select multiple URLs that explain the same term. One good link is enough.

**Context:**
Original Fragment: "{original_fragment}"
Reconstructed Text: "{reconstructed_text}"

**Candidate URLs:**
{list_of_urls}

Now, review the candidate URLs and return ONLY the 3 to 5 best URLs from that list, each on a new line. Do not find new URLs. Do not add any headers, explanations, or commentary."""
    
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    
    sorted_urls = [url.strip() for url in response.text.strip().split('\n') if url.strip()]
    return sorted_urls
