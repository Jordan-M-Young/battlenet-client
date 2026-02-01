from enum import Enum

PROFILE_ENDPOINTS = {
    "STATIC": "/sc2/static/profile/{region_id}",
    "METADATA": "/sc2/metadata/profile/{region_id}/{realm_id}/{profile_id}",
    "PROFILE": "/sc2/profile/{region_id}/{realm_id}/{profile_id}",
    "LADDER_SUMMARY": "/sc2/profile/{region_id}/{realm_id}/{profile_id}/ladder/summary",
    "LADDER": "/sc2/profile/{region_id}/{realm_id}/{profile_id}/ladder/{ladder_id}",
}


LADDER_ENDPOINTS = {
    "GRAND_MASTER": "/sc2/ladder/grandmaster/{region_id}",
    "SEASON": "/sc2/ladder/season/{region_id}",
}

ACCOUNT_ENDPOINTS = {"PLAYER": "/sc2/player/{account_id}"}


REGION_ID_KEY = "Region_ID"
REALM_ID_KEY = "Realm_ID"
REGION_HOST_KEY = "Region_Host"
OAUTH_AUTHORIZE_KEY = "Oauth_Authorize"
OAUTH_TOKEN_KEY = "Oauth_Token"


OAUTH_AUTHORIZE_URI = " https://oauth.battle.net/authorize"
OAUTH_TOKEN_URI = " https://oauth.battle.net/token"

OAUTH_AUTHORIZE_CHINA_URI = " https://oauth.battlenet.com.cn/authorize"
OAUTH_TOKEN_CHINA_URI = " https://oauth.battlenet.com.cn/token"


class Regions(Enum):
    US = {
        REGION_ID_KEY: 1,
        REALM_ID_KEY: 1,
        REGION_HOST_KEY: "https://us.api.blizzard.com/",
        OAUTH_AUTHORIZE_KEY: OAUTH_AUTHORIZE_URI,
        OAUTH_TOKEN_KEY: OAUTH_TOKEN_URI,
    }
    LATAM = {
        REGION_ID_KEY: 1,
        REALM_ID_KEY: 2,
        REGION_HOST_KEY: "https://us.api.blizzard.com/",
        OAUTH_AUTHORIZE_KEY: OAUTH_AUTHORIZE_URI,
        OAUTH_TOKEN_KEY: OAUTH_TOKEN_URI,
    }
    EU = {
        REGION_ID_KEY: 2,
        REALM_ID_KEY: 1,
        REGION_HOST_KEY: "https://eu.api.blizzard.com/",
        OAUTH_AUTHORIZE_KEY: OAUTH_AUTHORIZE_URI,
        OAUTH_TOKEN_KEY: OAUTH_TOKEN_URI,
    }
    RU = {
        REGION_ID_KEY: 2,
        REALM_ID_KEY: 2,
        REGION_HOST_KEY: "https://eu.api.blizzard.com/",
        OAUTH_AUTHORIZE_KEY: OAUTH_AUTHORIZE_URI,
        OAUTH_TOKEN_KEY: OAUTH_TOKEN_URI,
    }
    KO = {
        REGION_ID_KEY: 3,
        REALM_ID_KEY: 1,
        REGION_HOST_KEY: "https://kr.api.blizzard.com/",
        OAUTH_AUTHORIZE_KEY: OAUTH_AUTHORIZE_URI,
        OAUTH_TOKEN_KEY: OAUTH_TOKEN_URI,
    }
    TW = {
        REGION_ID_KEY: 3,
        REALM_ID_KEY: 2,
        REGION_HOST_KEY: "https://tw.api.blizzard.com/",
        OAUTH_AUTHORIZE_KEY: OAUTH_AUTHORIZE_URI,
        OAUTH_TOKEN_KEY: OAUTH_TOKEN_URI,
    }
    CN = {
        REGION_ID_KEY: 5,
        REALM_ID_KEY: 1,
        REGION_HOST_KEY: "https://gateway.battlenet.com.cn/",
        OAUTH_AUTHORIZE_KEY: OAUTH_AUTHORIZE_CHINA_URI,
        OAUTH_TOKEN_KEY: OAUTH_TOKEN_CHINA_URI,
    }


class RegionHost(Enum):
    NA = "https://us.api.blizzard.com/"
    EU = "https://eu.api.blizzard.com/"
    KO = "https://kr.api.blizzard.com/"
    TAI = "https://tw.api.blizzard.com/"
    CHI = "https://gateway.battlenet.com.cn/"


LOCALES = {
    "NA": {"en_US", "es_MX", "pt_BR"},
    "EU": {"en_GB", "es_ES", "fr_FR", "ru_RU", "de_DE", "pt_PT", "it_IT"},
    "KO": {"ko_KO"},
    "TAI": {"zh_TW"},
    "CHI": {"zh_CN"},
}
