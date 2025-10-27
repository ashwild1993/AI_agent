import os
import sys
from google import genai
from google.genai import types
from dotenv import load_dotenv
from config import *
from settings import MAX_CHARS
from functions.call_function import call_function




def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    args = sys.argv[1:]
    if not args or args == ["--verbose"]:
        print("error: missing prompt")
        sys.exit(1)
    verbose = "--verbose" in args
    if verbose:
        args.remove("--verbose")
    user_prompt = " ".join(args)

    messages = [
    types.Content(role="user", parts=[types.Part(text=user_prompt)])]  

    print("Response:")
    for _ in range(20):
        try:
            response =  client.models.generate_content(
                model='gemini-2.0-flash-001', 
                contents=messages,
                config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt))    
   
            if verbose:
                print(f"User prompt: {user_prompt}")
                print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
                print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

            for c in response.candidates:
                messages.append(c.content)    

            if response.function_calls:
                for fc in response.function_calls:
                    result_content = call_function(fc, verbose)
                    try:
                        resp = result_content.parts[0].function_response.response
                        print(resp.get("result") or resp.get("error", ""))
                    except Exception:
                        pass                    
                    messages.append(types.Content(role="user", parts=result_content.parts))
                continue
            if response.text:
                print("Final response:")
                print(response.text)
                break
        except Exception as e:
            # let the model see the error and recover
            messages.append(types.Content(role="user", parts=[types.Part(text=f"Tool error: {e}")]))
            continue                   


        


if __name__ == "__main__":
    main()
