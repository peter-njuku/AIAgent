import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import sys

from call_functions import call_function, available_functions    
from config import system_prompt

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

if len(sys.argv) < 2:
    print("Enter your prompt in your command")
    sys.exit(1)

messages = [
    types.Content(
        role="user",
        parts=[types.Part(text=sys.argv[1])]
    )
]

for turn in range(20):
    response = client.models.generate_content(
        model='gemini-2.0-flash-001',
        contents=messages,
        config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt),
    )

    for candidate in response.candidates:
        messages.append(candidate.content)

    if response.function_calls:
        function_responses = []
        for function_call_part in response.function_calls:
            function_call_result = call_function(function_call_part, verbose=False)
            if (
                not function_call_result.parts
                or not function_call_result.parts[0].function_response
            ):
                raise Exception("empty function call result")
            print(f"-> {function_call_result.parts[0].function_response.response}")
            function_responses.append(function_call_result.parts[0])

            messages.append(
                types.Content(
                    role="user",
                    parts=[function_call_result.parts[0]]
                )
            )

        if not function_responses:
            raise Exception("no function responses generated, exiting.")
        
    else:
        if response.text:
            print(f"AI Response: {response.text}")
        break