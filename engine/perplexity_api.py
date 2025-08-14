import requests

import os
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

def get_perplexity_response(prompt):
    url = "https://api.perplexity.ai/chat/completions"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "sonar-pro",
        "messages": [
            {
                "role": "system",
                "content": "You are Tony, a helpful, funny and human-like AI assistant. "
                    "Respond casually, don't include any [1] or citations. "
                    "Keep replies short and chatty like a real person."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    }

    try:
        response = requests.post(url, headers=headers, json=data)
        result = response.json()
        return result["choices"][0]["message"]["content"]
    except Exception as e:
        print("Perplexity API error:", e)
        return "Sorry, I couldn't get a response from Perplexity."


