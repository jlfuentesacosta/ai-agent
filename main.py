import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions

from functions.get_files_info import get_files_info

load_dotenv()

api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key = api_key)

def create_parser():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type = str, help = "User prompt")
    parser.add_argument("--verbose", action = "store_true", help = "Enable verbose output")
    args = parser.parse_args()

    return parser, args

def main():
    parser, args = create_parser()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    prompt = args.user_prompt
    response = client.models.generate_content(
        model = "gemini-3.1-flash-lite-preview",
        contents = messages,
        config=types.GenerateContentConfig(
            tools = [available_functions],
            system_instruction=system_prompt),

    )
    function_calls = response.function_calls

    if not response.usage_metadata:
        raise RuntimeError("Usage metadata is empty... something's wrong")


    if args.verbose == True:
        print(f"User prompt: {prompt}")
        print("Prompt tokens: ", response.usage_metadata.prompt_token_count)
        print("Response tokens: ", response.usage_metadata.candidates_token_count)

    if not function_calls == None:
        for fc in function_calls:
            print(f"Calling function:\n{fc.name}({fc.args})\n")

    print(f"AI agent answered:\n{response.text}\n")


if __name__ == "__main__":
    main()
