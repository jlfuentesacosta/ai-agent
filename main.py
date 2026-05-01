import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function

from functions.get_files_info import get_files_info

load_dotenv()

api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key = api_key)
MODEL_TO_USE =  "gemini-2.5-flash"

def create_parser():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type = str, help = "User prompt")
    parser.add_argument("--verbose", action = "store_true", help = "Enable verbose output")
    args = parser.parse_args()

    return parser, args

def main():
    parser, args = create_parser()
    prompt = args.user_prompt
    messages = [
        types.Content(
            role="user", 
            parts=[types.Part(text=prompt)]
        )
    ]

    max_iter = 20
    for i in range(max_iter):
        print(f"Going to the iteration number {i+1}")
        response = client.models.generate_content(
            model = MODEL_TO_USE,
            contents = messages,
            config=types.GenerateContentConfig(
                tools = [available_functions],
                system_instruction=system_prompt),

        )
        function_calls = response.function_calls

        if not response.usage_metadata:
            raise RuntimeError("Usage metadata is empty... something's wrong")

        verbose_fn_response = args.verbose

        if verbose_fn_response == True:
            print(f"User prompt: {prompt}")
            print("Prompt tokens: ", response.usage_metadata.prompt_token_count)
            print("Response tokens: ", response.usage_metadata.candidates_token_count)

        function_results = []
        if function_calls is not None:
            for fc in function_calls:
                print(f"Calling function:\n{fc.name}({fc.args})\n")
                function_call_result = call_function(fc, verbose = verbose_fn_response)

                if not function_call_result.parts:
                    raise Exception("No parts in function_call_result...")
                if not function_call_result.parts[0].function_response:
                    raise Exception("No function response...")
                if not function_call_result.parts[0].function_response.response:
                    raise Exception("No function response.response lol ...")

                function_results.append(function_call_result.parts[0])

                if verbose_fn_response:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
        else:
            print(f"AI agent answered:\n{response.text}\n")
            break


        # Preserve history in messages
        for cand in response.candidates:
            messages.append(cand)

        # Preserve function calls results in messages
        messages.append(
            types.Content(
                role="user",
                parts=function_results,
            )
        )

        if i == max_iter-1:
            print(f"AI agent answered:\n{response.text}\n")
            break


if __name__ == "__main__":
    main()
