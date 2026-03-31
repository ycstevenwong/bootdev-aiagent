import argparse
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from functions.call_function import available_functions, call_function
def main():
    verbose = False

    if len(os.sys.argv) < 2:
        os.sys.exit(1)
    elif len(os.sys.argv) == 3:
        if "--verbose" == os.sys.argv[2]:
            verbose = True
    
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError("API key not set")
    client = genai.Client(api_key=api_key)
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    for count in range(20):

        response = client.models.generate_content(
            model='gemini-2.5-flash', 
            contents=messages,
            config=types.GenerateContentConfig(tools=[available_functions],system_instruction=system_prompt)
            )
        messages += list(map(lambda ele: ele.content, response.candidates))
        if response.usage_metadata != None:
            if args.verbose:
                print(f"User prompt: {args.user_prompt}")
                print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
                print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        else:
            raise RuntimeError("API key fail")
        if response.function_calls != None:
            for function_call in response.function_calls:
                print(f"Calling function: {function_call.name}({function_call.args})")
            function_call_result = call_function(response.function_calls[0])
            
            if function_call_result.parts == None:
                raise Exception("function call result parts is empty")
            function_response = function_call_result.parts[0].function_response.response
            if function_response == None:
                raise Exception("Function response is empty")
            messages.append(function_call_result)
            if verbose:
                print(f"-> {function_response}")
            if count == 20:
                print(f"something wrong")
                break
        else:
            print(f"Response: {response.text}")
    
if __name__ == "__main__":
    main()
