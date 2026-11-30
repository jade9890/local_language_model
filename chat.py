
import json
import urllib.request

url = "http://localhost:11434/api/generate"

data = {
    "model": "gemma3",
    "prompt": "Explain what machine learning is in 2 sentences.",
    "stream": False
}

# Convert Python dictionary into JSON
body = json.dumps(data).encode("utf-8")

# Send request to Ollama
request = urllib.request.Request(
    url,
    data=body,
    headers={"Content-Type": "application/json"}
)

# Receive response
with urllib.request.urlopen(request) as response:
    result = json.loads(response.read().decode("utf-8"))

print(result["response"])

