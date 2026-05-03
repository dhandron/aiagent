import os
import sys
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions
from call_function import call_function



def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key is None:
        raise RuntimeError("api key not found")

    client = genai.Client(api_key=api_key)
    
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]


    for _ in range(20):
        #prompt = args.user_prompt
        response = client.models.generate_content(model="gemini-2.5-flash", 
                                                contents=messages,
                                                config=types.GenerateContentConfig(tools=[available_functions],
                                                                                    system_instruction=system_prompt, 
                                                                                    #temperature=0
                                                                                    ))
        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)

        if response.usage_metadata is None:
            raise RuntimeError("usage_metadata is None.  Maybe a failed API request")
        if response.function_calls:
            function_results = []
            for call in response.function_calls:
                #print(f"main(): Calling function: {call.name}({call.args})")
                function_call_result = call_function(call, verbose=False)
                if not function_call_result.parts:
                    raise Exception("function_call_recult has empty .parts")
                if function_call_result.parts[0].function_response is None:
                    raise Exception('function_response is None')
                if function_call_result.parts[0].function_response.response is None:
                    raise Exception('function_response.response is None')
                function_results.append(function_call_result.parts[0])
            messages.append(types.Content(role="user", parts=function_results))
        else:
            print(f"Response: \n{response.text}")
            return
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
            print(f"-> {function_call_result.parts[0].function_response.response}")
 
    print("maximum number of iterations exceeded")
    sys.exit(1)

if __name__ == "__main__":
    main()
