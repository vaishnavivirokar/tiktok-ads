class OAuthClient:
    def __init__(self):
        self.token = "valid_token"

    def is_token_valid(self):
        return self.token == "valid_token"
