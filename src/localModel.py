import time
import requests #library to request http
                #send POST request to Ollama API so can communicate with local models
import json #able to analyze JavaScript Object Notation format returned by Ollama API
#JSON: universal language of web APIs
from pathlib import Path #handle file paths in a way that works across different operating systems

#glm-4.7-flash:q4_K_M   19GB
#glm-4.7-flash:q8_0     31GB
MODEL = "baichuan-inc/baichuan-m2-32b:q4_K_M" #qwen3:32b, gemma3:27b, deepseek-r1:32b, deepseek-r1:70b, gemma4:31b
FILE = Path("data") / "sample_report.txt" #use Path object for cross-platform compatibility
OLLAMA_API_URL = "http://localhost::11434/api/generate"  #service location; Ollama running on own computer (default port)

with open(FILE, "r", encoding="utf-8") as f:    #utf-8 code for chinese reports; give file to variable f
    prompt = f.read()   #read FILE and store it in prompt as a single string字符串

print(f"Using model: {MODEL}")
print(f"Model output: \n")

payload = { #create JSON 
    "model": MODEL,
    "prompt": prompt,
    "stream": True,  #typing effect, one character at a time
}

start = time.time()
response_text = ""  #create empty string to store any output content returned by model

with requests.post(OLLAMA_API_URL, json=payload, stream=True, timeout=600) as resp:
    #send HTTP POST request        #change payload to JSON      #10min max     #send as variable resp
# WITH STATEMENT: ensure close connection after request is done
    resp.raise_for_status() #check HTTP status code: if 200, success; if 404 or 500: error
                            #1xx:信息, 2xx: success, 3xx:重定向, 4xx:客户端error, 5xx:服务器error
    for line in resp.iter_lines():  #Ollama sends MULTIPLE JSON objects, one per line, returns output one line at a time
        if line:    #skip empty lines, only process non-empty lines
            data = json.loads(line) #conver every line of JSON string to python dictionary
                #JSON string from Ollama: line='{"response": "CT shows", "done": false}'
                #After json.loads(): data = {
                #                       "response": "CT shows",
                #                       "done": False
                #                     }     Now Python can access data["response"]
            chunk = data.get("response", "")    #extract the text chunk
            print(chunk, end="", flush=True)
                    #print without newline; immediate display
            response_text += chunk  #append each chunk to string, saving to file

end = time.time()

print(f"Total Time: {end-start:.2f} seconds")