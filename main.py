import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse
from prompts import system_prompt
from call_function import available_functions, call_function

def main():
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")

    if api_key == None:
        raise RuntimeError("Openrouter api key is missing")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key= api_key,
    )

    #args parse code
    parser = argparse.ArgumentParser(description="chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    # list of messages for chat
    messages = [
                {"role": "system", "content": f"{system_prompt}" },
                { "role": "user", "content": f"{args.user_prompt}"}
    ]

    for _ in range(20):
        response = client.chat.completions.create(
            model = "openrouter/free",
            messages = messages,
            tools=available_functions,
            temperature=0,
        )
        message = response.choices[0].message
        messages.append(message)

        if not response.usage:
            raise RuntimeError("Failed Api request")

        if args.verbose:
            token_state = (
                f"User prompt:{args.user_prompt}\n"
                f"Prompt tokens: {response.usage.prompt_tokens}\n"
                f"Response tokens: {response.usage.completion_tokens}"
            )
            print(token_state)

        if message.tool_calls:
            for tool_call in message.tool_calls:
                result_message = call_function(tool_call, args.verbose)
                if not result_message["content"]:
                    raise Exception("Empty tool response")
                if args.verbose:
                    print(f"-> {result_message['content']}")
                messages.append(result_message)
        else:
            print(message.content)
            return
    raise SystemExit("Agent reached its iteration limit without a final response")
        


if __name__ == "__main__":
    main()
