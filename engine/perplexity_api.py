import requests

API_KEY = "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"  # your real key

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




# import json
# import requests
# import os

# # ======== CONFIG ========
# API_KEY = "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"  # Your real key
# # ========================

# def load_dataset(file_path):
#     """Load local Hugging Face-style dataset JSON."""
#     try:
#         with open(file_path, "r", encoding="utf-8") as f:
#             data = json.load(f)
#         print(f"✅ Loaded {len(data)} conversation items from {file_path}")
#         return data
#     except FileNotFoundError:
#         print(f"❌ Dataset file not found: {file_path}")
#         return []
#     except json.JSONDecodeError as e:
#         print(f"❌ Error decoding JSON: {e}")
#         return []

# def get_local_response(user_input, dataset):
#     """Search dataset for a matching question (case-insensitive)."""
#     for item in dataset:
#         conversations = item.get("conversations", [])
#         for idx, convo in enumerate(conversations):
#             if convo.get("from") == "human" and user_input.lower() in convo.get("value", "").lower():
#                 if idx + 1 < len(conversations):
#                     return conversations[idx + 1].get("value", "")
#     return None

# def get_perplexity_response(prompt):
#     """Query Perplexity Sonar Pro model."""
#     url = "https://api.perplexity.ai/chat/completions"
#     headers = {
#         "Authorization": f"Bearer {API_KEY}",
#         "Content-Type": "application/json"
#     }
#     data = {
#         "model": "sonar-pro",
#         "messages": [
#             {
#                 "role": "system",
#                 "content": (
#                     "You are Tony, a helpful, funny and human-like AI assistant. "
#                     "Respond casually, don't include citations. "
#                     "Keep replies short and chatty like a real person."
#                 )
#             },
#             {
#                 "role": "user",
#                 "content": prompt
#             }
#         ]
#     }
#     try:
#         response = requests.post(url, headers=headers, json=data)
#         response.raise_for_status()
#         result = response.json()
#         return result["choices"][0]["message"]["content"]
#     except requests.RequestException as e:
#         print("❌ Perplexity API request error:", e)
#         return "Sorry, I couldn't get a response from Perplexity."
#     except (KeyError, IndexError):
#         return "Sorry, I couldn't understand Perplexity's response."

# if __name__ == "__main__":
#     # Ask user for dataset path
#     dataset_path = input("Enter the full path to your dataset file (e.g. C:\\Users\\Abhi\\Downloads\\tony_dataset.json): ").strip()

#     if not os.path.isfile(dataset_path):
#         print(f"❌ File not found: {dataset_path}")
#         exit()

#     dataset = load_dataset(dataset_path)

#     while True:
#         user_query = input("You: ").strip()
#         if user_query.lower() in ["exit", "quit"]:
#             print("👋 Goodbye!")
#             break

#         # First try local dataset
#         local_answer = get_local_response(user_query, dataset)

#         if local_answer:
#             print("Tony AI (Local):", local_answer)
#         else:
#             # Fallback to Perplexity
#             print("Tony AI (Perplexity):", get_perplexity_response(user_query))








# #========================


# # engine/perplexity_api.py
# import os
# import requests

# # Read API key from environment variable by default (safer).
# # You can also pass a key directly to get_perplexity_response() if needed.
# DEFAULT_API_KEY = os.getenv("PPLX_API_KEY", None)

# API_URL = "https://api.perplexity.ai/chat/completions"
# REQUEST_TIMEOUT = 20  # seconds

# def get_perplexity_response(prompt, api_key=None, model="sonar-pro"):
#     """
#     Query Perplexity's chat completions (sonar-pro).
#     Returns the assistant's text response (string) or None on failure.
#     """
#     key = api_key or DEFAULT_API_KEY
#     if not key:
#         # No API key configured
#         print("Perplexity: API key not provided.")
#         return None

#     headers = {
#         "Authorization": f"Bearer {key}",
#         "Content-Type": "application/json",
#     }
#     data = {
#         "model": model,
#         "messages": [
#             {
#                 "role": "system",
#                 "content": (
#                     "You are Tony, a helpful, friendly AI assistant. "
#                     "Respond conversationally and briefly. Do not include external citations."
#                 )
#             },
#             {
#                 "role": "user",
#                 "content": prompt
#             }
#         ]
#     }

#     try:
#         resp = requests.post(API_URL, headers=headers, json=data, timeout=REQUEST_TIMEOUT)
#         resp.raise_for_status()
#         j = resp.json()
#         # Defensive access
#         choice = j.get("choices")
#         if not choice or not isinstance(choice, list):
#             return None
#         message = choice[0].get("message", {})
#         return message.get("content")
#     except requests.RequestException as e:
#         print("Perplexity API request error:", e)
#         return None
#     except Exception as e:
#         print("Perplexity: unexpected error parsing response:", e)
#         return None
