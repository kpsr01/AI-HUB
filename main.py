import sys
from reconstructor import reconstruct_text
from searcher import search_context
from url_sort import sort_urls

def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py \"your fragmented text here\"")
        sys.exit(1)
    
    original_fragment = sys.argv[1]
    
    reconstructed_text = reconstruct_text(original_fragment)
    
    urls = search_context(original_fragment, reconstructed_text)
    
    sorted_urls = sort_urls(original_fragment, reconstructed_text, urls)
    
    print("--- RECONSTRUCTION REPORT ---")
    print("\n[Original Fragment]")
    print(f"> \"{original_fragment}\"")
    print("\n[AI-Reconstructed Text]")
    print(f"> \"{reconstructed_text}\"")
    print("\n[Contextual Sources]")
    for url in sorted_urls:
        print(f"* {url}")

if __name__ == "__main__":
    main()
