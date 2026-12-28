import os
import time
import requests
import json
from pathlib import Path 

MODEL = "meta/llama-3.3-70b-instruct"
FILE = Path("data") / "sample_report.txt"
API_URL = "https://models.github.ai/inference/chat/completions"
API_KEY = os.environ.get("API_KEY")

#open file in read mode with UTF-8 encoding
with open(FILE, "r", encoding="utf-8") as f:
    prompt = f.read()   #read entire file content into prompt variable
    #WITH STATEMENT: auto-close the file after reading

#HTTP Headers
headers = {
    "Authorization": f"Bearer {API_KEY}",   #add API key as Bearer token for authentication --> standard HTTP authentication method
                    #Bearer means whoever holds this token has permission, so API sees KEY as valid and approve response
    "Content-Type": "application/json"  #tell API we're sending JSON data
}

#Request Payload
payload = {
    "model": MODEL,
    "messages": [{"role": "user", "content": prompt}],
    "stream": True  #=True then receive response in chunks, =False then 一问一答
}

print(f"Using model: {MODEL}")
print(f"Model output:\n")

start = time.time()
response_text = ""

with requests.post(API_URL, headers=headers, json=payload, stream=True, timeout=600) as resp:
#WITH statement: ensure connection close properly
#send POST request with 600 second timeout
    resp.raise_for_status() #check if status code indicates an error (4xx/5xx status codes); if error exists, it "raises" (throw) an exception that stop program
    for line in resp.iter_lines():  #iterate thru each line of the streaming response
        if line:    #skip empty lines
            line = line.decode("utf-8") #convert bytes to string
            if line.startswith("data: "):   #check if line follows SSE format
                data_str = line[6:] #extract JSON string by removing "data: " prefix (fist 6 chars)
                if data_str == "[DONE]":    #marker indicating end of stream
                    break   #exit loop when streaming complete
                try:
                    data = json.loads(data_str) #parse JSON string into python dictionary

                    #check if 'choices' exists in response AND it's not empty
                    if "choices" in data and len(data["choices"]) > 0:
                        #navigate nested structure: data['choices'][0]['delta']['content']
                        #you can know what's inside the response by checking the API documentation
                        chunk = data["choices"][0].get("delta", {}).get("content", "")
                        if chunk:   #if content exists (non-empty)
                            print(chunk, end="", flush=True)    #print immediately without newline or buffering
                                #print("Hello") --> Output: Hello\n
                                #print("Hello", end="") --> Output: Hello (no line breaks)
                                #flush=True then no buffering: immediately display every single output
                            response_text += chunk
                except json.JSONDecodeError:    #invalid JSON trigger this error, correct format: json.loads('{"name": "john"}')
                    continue
                #API might send incomplete chunks, then skip and continue processing until next chunk that completes the JSON appear

end = time.time()
print(f"\nTime: {end-start:.2f} seconds")