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
    
    if len(sys.argv) < 2:
        raise Exception("You must provide at least one argument.")
    user_prompt = sys.argv[1]
    
    print("Hello from aichatbot!")
    response = client.models.generate_content(
        model='gemini-2.0-flash-001', contents=f'{user_prompt}'
    )
    
    usage = response.usage_metadata
    prompt_tokens = usage.prompt_token_count
    response_tokens = usage.candidates_token_count
    
    # Check if '--verbose' was passed
    if '--verbose' in sys.argv:
        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens: {prompt_tokens}")
        print(f"Response tokens: {response_tokens}")
    
    print(response.text)
    14
if __name__ == "__main__":
    main()
