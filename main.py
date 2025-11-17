import sys
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file
from functions.call_function import call_function


load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found. Did you put it in .env?")

client = genai.Client(api_key=api_key)

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_run_python_file,
        schema_get_file_content,
        schema_write_file,
    ]
)

def main():
    
    system_prompt = """
    You are a helpful AI coding agent.

    When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

    - List files and directories
    - Read file contents
    - Execute Python files with optional arguments
    - Write or overwrite files

    All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
    """
    
    if len(sys.argv) < 2:
        raise Exception("You must provide at least one argument.")
    user_prompt = sys.argv[1]
    
    print("Hello from aichatbot!")
    
    config=types.GenerateContentConfig(
        tools=[available_functions], 
        system_instruction=system_prompt
    )
    
    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
]
    
    # Check if '--verbose' was passed
    verbose_flag = "--verbose" in sys.argv
    
    max_iters = 20
    for i in range(0, max_iters):
        
    
        response = client.models.generate_content(
            model='gemini-2.0-flash-001', 
            contents=messages,
            config=config,
        )
        
        if response is None or response.usage_metadata is None:
            print("response is malformed")
            return
        
        usage = response.usage_metadata
        prompt_tokens = usage.prompt_token_count
        response_tokens = usage.candidates_token_count
        
        if response.candidates:
            for candidate in response.candidates:
                if candidate is None or candidate.content is None:
                    continue
                messages.append(candidate.content)
        
        if response.function_calls:
            for function_call_part in response.function_calls:
                result = call_function(function_call_part, verbose_flag)
                messages.append(
                    types.Content(
                        role="user",
                        parts=[types.Part(text=str(result))]
                    )
                )
        
        if response.function_calls:
            continue  # loop again after appending tool results

        if response.text:
            print(response.text)
            break  # finished

if __name__ == "__main__":
    main()
