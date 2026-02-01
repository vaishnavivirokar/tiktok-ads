def explain_error(error):
    mapping = {
        "Geo restriction: 403":
            "Your TikTok Ads account is restricted in this region.",
        "Invalid or expired OAuth token":
            "Your login session expired. Please re-authenticate."
    }

    return mapping.get(error, error)
