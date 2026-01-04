import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

def main():
    contents=args.user_prompt
    messages = [types.Content(role="user", parts=[types.Part(text=contents)])]
    response = client.models.generate_content(
    model='gemini-2.5-flash', contents=messages)

    usage = response.usage_metadata
    if usage != None:
        if args.verbose:
            print(f"User prompt: {contents}")
            print(f"Prompt tokens: {usage.prompt_token_count}")
            print(f"Response tokens: {usage.candidates_token_count}")

        print(f"Response: {response.text}")
    else:
        raise RuntimeError("Failed API request")


if __name__ == "__main__":
    main()
