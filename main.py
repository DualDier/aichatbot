import sys
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found. Did you put it in .env?")

client = genai.Client(api_key=api_key)

def main():
    if len(sys.argv) >= 1:
        prompt = sys.argv[1]
    else:
        raise Exception("Please provide a prompt.")
        
    print("Hello from aichatbot!")
    response = client.models.generate_content(
        model='gemini-2.0-flash-001', contents=f'{prompt}'
    )
    
    usage = response.usage_metadata
    prompt_token_count = usage.prompt_token_count
    candidates_token_count = usage.candidates_token_count
    
    
    print(response.text)
    print(f"Prompt tokens: {prompt_token_count}")
    print(f"Response tokens: {candidates_token_count}")
    
    
        
    


if __name__ == "__main__":
    main()
