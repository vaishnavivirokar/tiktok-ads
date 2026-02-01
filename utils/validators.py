def validate_business_rules(ad):
    if ad["objective"] == "Conversions" and not ad["creative"]["music_id"]:
        return False, "Music is required for Conversion campaigns"

    if len(ad["campaign_name"]) < 3:
        return False, "Campaign name too short"

    if len(ad["creative"]["text"]) > 100:
        return False, "Ad text exceeds 100 characters"

    return True, None
