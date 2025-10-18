import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

def reconstruct_text(fragment):
    client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))
    
    prompt = f"""You are "Chronos," an AI digital archeologist and an expert in early internet culture (1990-2009). Your mission is to analyze fragmented text from old forums, chat logs, and websites, considering their unique linguistic style and cultural context.

Your task is to reconstruct the provided fragment into a single, coherent sentence that a modern reader can easily understand. You must expand all slang and abbreviations while preserving the original intent.

Follow this internal thought process:
1.  **Identify:** Pinpoint all slang, abbreviations, and cultural references in the fragment.
2.  **Contextualize:** Determine the likely context (e.g., online gaming, social media, file-sharing) to accurately interpret the terms.
3.  **Reconstruct:** Weave the expanded terms into a natural, grammatically correct sentence.

Example:
Original Fragment: "smh at the top 8 drama. ppl need to chill. g2g, ttyl."
Reconstructed Text: "Shaking my head at the drama surrounding the 'Top 8' friends list on MySpace. People need to relax. I have got to go, talk to you later."

Now, reconstruct the following fragment. Your output MUST be ONLY the final reconstructed text. Do not add any preamble, labels, or explanations.

Fragment: "{fragment}" """
    
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    
    return response.text.strip()
