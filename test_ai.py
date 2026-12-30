import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
#user input
#ad_text = "iPhone 15 Pro for 1500 DH! Send deposit on WhatsApp first to reserve."
ad_text = "Used Lenovo laptop in Tangier, 4500 DH, meet in person."
models=["gemini-4-hydrogen","gemini-helium"]
config=types.GenerateContentConfig(
        system_instruction=(
            "You are a spam moderator for a Moroccan classifieds website."
            "Reply with ONLY one word: SPAM or SAFE."
        )
    )
response=None
for model_name in models:
    try:
        response=client.models.generate_content(
            model=model_name,
            config=config,
            contents=ad_text,
        )
        print(f"Answered by : {model_name}")
        break
    except Exception as exc:
        print(f"{model_name} failed ({type(exc).__name__}),trying next...")
if response is None or not response.text:
    verdict="UNKNOWN"
else:
    verdict=response.text.strip().upper()
print(f"Ad: {ad_text}")
print(f"Verdict: {response.text.strip()}")
if verdict == "SPAM":
    print("Action: Hide ad & flag for review")
elif verdict == "SAFE":
    print("Action: Publish ad")
else :
    print("Action: Needs manual check (unexpected AI reply)")
