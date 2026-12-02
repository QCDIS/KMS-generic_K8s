"""
AAI / ENVRI-ID authentication helpers — OIDC Authorization Code + PKCE
against the ENVRI RCIAM federation, plus userinfo-based token validation.
"""
import logging
from django.conf import settings
from requests_oauthlib import OAuth2Session

logger = logging.getLogger(__name__)


class AAIConfigurationError(Exception):
    pass


def is_configured():
    return bool(settings.AAI_CLIENT_ID) and settings.AAI_ENVRI_ID_ENABLED


def _require_configured():
    if not is_configured():
        raise AAIConfigurationError("ENVRI-ID login is not configured/enabled.")


def get_oauth_session(state=None, token=None):
    _require_configured()
    return OAuth2Session(
        client_id=settings.AAI_CLIENT_ID,
        redirect_uri=settings.AAI_REDIRECT_URI,
        scope=settings.AAI_SCOPES,
        state=state,
        token=token,
        pkce=settings.AAI_PKCE_METHOD,
    )


def build_authorization_url():
    _require_configured()
    oauth = get_oauth_session()
    authorization_url, state = oauth.authorization_url(settings.AAI_AUTHORIZATION_URL)
    code_verifier = oauth._code_verifier          # <-- was oauth._client.code_verifier
    return authorization_url, state, code_verifier


def fetch_token(state, code_verifier, authorization_response):
    _require_configured()
    oauth = get_oauth_session(state=state)
    oauth._code_verifier = code_verifier          # <-- was oauth._client.code_verifier = ...
    return oauth.fetch_token(
        settings.AAI_TOKEN_URL,
        authorization_response=authorization_response,
        client_secret=settings.AAI_CLIENT_SECRET,
        include_client_id=True,
    )

def get_userinfo(access_token):
    oauth = get_oauth_session(token={"access_token": access_token, "token_type": "Bearer"})
    response = oauth.get(settings.AAI_USERINFO_URL)
    response.raise_for_status()
    return response.json()


def validate_bearer_token(bearer_token):
    """Reference pattern from the AAI integration notes, for validating
    incoming Authorization: Bearer tokens on API endpoints."""
    import requests
    _require_configured()
    headers = {"Authorization": f"Bearer {bearer_token}"}
    try:
        auth_response = requests.get(settings.AAI_USERINFO_URL, headers=headers, timeout=10)
        if auth_response.status_code == 200:
            return auth_response.json()
        logger.warning("AAI token validation failed with status %s", auth_response.status_code)
        return None
    except requests.RequestException as exc:
        logger.error("AAI authorization call failed: %s", exc)
        return None


def build_logout_url(id_token=None):
    from urllib.parse import urlencode
    _require_configured()
    params = {
        "post_logout_redirect_uri": settings.AAI_POST_LOGOUT_REDIRECT_URI,
        "client_id": settings.AAI_CLIENT_ID,
    }
    if id_token:
        params["id_token_hint"] = id_token
    return f"{settings.AAI_LOGOUT_URL}?{urlencode(params)}"