import os
import time
from pathlib import Path
from google import genai
from google.genai import types

MODEL = "gemini-3.1-pro-preview"
FILE = Path("data") / "sample_report.txt"
API_KEY = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=API_KEY)

#open file in read mode with UTF-8 encoding
with open(FILE, "r", encoding="utf-8") as f:
    prompt = f.read()   #read entire file content into prompt variable
    #WITH STATEMENT: auto-close the file after reading

print(f"Using model: {MODEL}")
print(f"Model output:\n")

start = time.time()
response_text = ""

try:
    response = client.models.generate_content_stream(model=MODEL, contents=prompt)
    for chunk in response:
        if chunk.text:
            print(chunk.text, end="", flush=True)
            response_text += chunk.text

except Exception as e:
    print(f"\n Error: {e}")

end = time.time()
print(f"\nTime: {end-start:.2f} seconds")
