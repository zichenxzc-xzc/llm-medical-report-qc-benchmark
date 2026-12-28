import os
import time
from pathlib import Path
from openai import OpenAI

MODEL = "gpt-5.5"
FILE = Path("data") / "sample_report.txt"
API_KEY = os.environ.get("OPENAI_API_KEY")

client = OpenAI(api_key=API_KEY)

#open file in read mode with UTF-8 encoding
with open(FILE, "r", encoding="utf-8") as f:
    prompt = f.read()   #read entire file content into prompt variable
    #WITH STATEMENT: auto-close the file after reading

print(f"Using model: {MODEL}")
print(f"Model output:\n")

start = time.time()
response_text = ""

try:
    with client.responses.stream(model=MODEL, input=prompt) as stream:
        for event in stream:
            if event.type == "response.output_text.delta":
                print(event.delta, end="", flush=True)
                response_text += event.delta

except Exception as e:
    print(f"\n Error: {e}")

end = time.time()
print(f"\nTime: {end-start:.2f} seconds")