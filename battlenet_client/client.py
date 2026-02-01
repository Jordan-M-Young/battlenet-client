from requests import Response, get, post
import constants as k
# url = "https://oauth.battle.net/token"

# client_id = "<developer client id>"
# client_secret = "<developer secret>"
# redirect_uri = "<redirect URI used in authorize request>"
# authorization_code = "<authorization code>"

# response = requests.post(
#     url,
#     auth=(client_id, client_secret),  # Basic Auth
#     data={
#         "redirect_uri": redirect_uri,
#         "grant_type": "authorization_code",
#         "code": authorization_code,
#     },
# )


class BattleNetClient:
    def __init__(self, oauth_id: str, oauth_secret: str, region_host: k.Regions):
        # oauth id and secret
        self.oauth_id = oauth_id
        self.oauth_secret = oauth_secret

        # api base url
        self.host = region_host.value[k.REGION_HOST_KEY]

    def get_oauth_token(self) -> str:
        # response = post(
        #             self.token_host,
        #             auth=(self.oauth_id, self.oauth_secret),  # Basic Auth
        #             data={
        #                 "redirect_uri": redirect_uri,
        #                 "grant_type": "authorization_code",
        #                 "code": authorization_code,
        #             },
        #         )
        return ""


class Sc2Client(BattleNetClient):
    def __init__(self, oauth_id, oauth_secret):
        super().__init__(oauth_id, oauth_secret)

    def get_static_profile(self) -> Response:
        pass

    def get_profile_metadata(self, profile_id: str) -> Response:
        pass

    def get_profile(self, profile_id: str) -> Response:
        pass

    def get_profile_ladder_summary(self, profile_id: str) -> Response:
        pass

    def get_profile_ladder(self, profile_id: str) -> Response:
        pass

    def get_ladder_grandmaster(self) -> Response:
        pass

    def get_ladder_season(self) -> Response:
        pass

    def get_player_account(self) -> Response:
        pass
