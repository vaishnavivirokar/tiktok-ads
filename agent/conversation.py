from core.llm_client import call_llm
from core.prompt import SYSTEM_PROMPT, STRUCTURED_OUTPUT_PROMPT
from services.oauth import authenticate
from services.tiktok_ads import validate_music, submit_ad
from utils.validators import validate_business_rules
from utils.errors import explain_error

def run_agent():
    memory = []

    token, error = authenticate()
    if error:
        print(error["message"])
        return

    print(" Authenticated")

    # Campaign
    campaign_name = input("Campaign name: ")
    objective = input("Objective (Traffic / Conversions): ")

    # Creative
    ad_text = input("Ad text: ")
    cta = input("CTA: ")

    # Music logic
    music_id = None
    if objective == "Conversions":
        music_id = input("Music ID (required): ")
    else:
        choice = input("Use music? (yes/no): ")
        if choice == "yes":
            music_id = input("Music ID: ")

    if music_id:
        valid, err = validate_music(music_id)
        if not valid:
            print(f" Music validation failed: {err}")
            return

    # LLM structured output
    user_prompt = f"""
Campaign: {campaign_name}
Objective: {objective}
Text: {ad_text}
CTA: {cta}
Music ID: {music_id}
"""

    payload_json = call_llm(SYSTEM_PROMPT, STRUCTURED_OUTPUT_PROMPT + user_prompt)

    ad_payload = eval(payload_json)

    valid, err = validate_business_rules(ad_payload)
    if not valid:
        print(f" Validation error: {err}")
        return

    success, response = submit_ad(ad_payload, token)
    if not success:
        print(" Submission failed:", explain_error(response))
        return

    print("", response)
