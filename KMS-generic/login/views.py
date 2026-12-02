import logging

from django.conf import settings
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404
from datetime import datetime, timedelta
from users.models import UserProfile

from . import aai

logger = logging.getLogger(__name__)

# ... generate_schedule_list / register_view unchanged ...

####### UPDADE THE SCHEDULER CODE FROM THE previous commit #########
####### UPDADE THE SCHEDULER CODE FROM THE previous commit #########
####### UPDADE THE SCHEDULER CODE FROM THE previous commit #########
####### UPDADE THE SCHEDULER CODE FROM THE previous commit #########
####### UPDADE THE SCHEDULER CODE FROM THE previous commit #########
####### UPDADE THE SCHEDULER CODE FROM THE previous commit #########


def _establish_session(request, user, user_profile):
    """Populate the same session keys used by the local-password login path,
    so the rest of the app (scheduler, role checks, etc.) works unchanged."""
    request.session['user'] = user_profile.user_name or user.username
    request.session['RI'] = user_profile.RI_name
    request.session['user_id'] = user.username
    request.session['id'] = user.id
    request.session['role'] = user_profile.role


def login_view(request):
    print("You are inside post method ...")

    # ENVRI-ID (AAI) branch: triggered by the "Sign in with ENVRI-ID" link,
    # e.g. /search/accounts/login/?provider=envri-id
    if request.GET.get('provider') == 'envri-id':
        if not aai.is_configured():
            return render(request, 'login/login.html', {
                "form": AuthenticationForm(),
                "aai_error": "ENVRI-ID login is not configured.",
            })
        authorization_url, state, code_verifier = aai.build_authorization_url()
        request.session['aai_oauth_state'] = state
        request.session['aai_code_verifier'] = code_verifier
        print("Printing auth url", authorization_url)
        return redirect(authorization_url)

    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            login(request, form.get_user())

            print("User information after logging in", form.get_user())

            user = get_object_or_404(User, username=form.get_user())
            print('Printing user', user)
            user_id = user.id
            if UserProfile.objects.filter(user=user).exists():
                user_profile = UserProfile.objects.get(user=user)
                request.session['user'] = user_profile.user_name
                request.session['RI'] = user_profile.RI_name
                request.session['user_id'] = str(form.get_user())
                request.session['id'] = user.id
                request.session['role'] = user_profile.role
            else:
                user_profile = None
                request.session['user'] = None
                request.session['RI'] = None
                request.session['user_id'] = None
                request.session['id'] = None
                request.session['role'] = 0

            print("Printing the session variables ...", request.session["user"], request.session["RI"])

            return redirect("users:scheduler")
    else:
        form = AuthenticationForm()

    return render(request, 'login/login.html', { "form": form })


def aai_callback_view(request):
    """Handle the redirect back from ENVRI-ID: exchange the code, validate
    the token via userinfo, and log the mapped local user in."""
    error = request.GET.get('error')
    if error:
        logger.warning("AAI login failed: %s", error)
        return render(request, 'login/login.html', {
            "form": AuthenticationForm(),
            "aai_error": "ENVRI-ID login was cancelled or failed.",
        })
    print("AAI Callback view ...")
    state = request.session.get('aai_oauth_state')
    code_verifier = request.session.get('aai_code_verifier')
    if not state or not code_verifier or request.GET.get('state') != state:
        logger.warning("AAI callback state mismatch")
        return render(request, 'login/login.html', {
            "form": AuthenticationForm(),
            "aai_error": "Login session expired, please try again.",
        })

    authorization_response = request.build_absolute_uri()
    try:
        token = aai.fetch_token(state, code_verifier, authorization_response)
        claims = aai.get_userinfo(token['access_token'])
    except Exception as exc:
        logger.error("AAI token exchange/validation failed: %s", exc)
        return render(request, 'login/login.html', {
            "form": AuthenticationForm(),
            "aai_error": "Could not verify your ENVRI-ID login. Please try again.",
        })
    finally:
        request.session.pop('aai_oauth_state', None)
        request.session.pop('aai_code_verifier', None)

    sub = claims.get('sub')
    email = claims.get('email', '')
    preferred_username = claims.get('preferred_username') or sub
    display_name = claims.get('name') or preferred_username
    voperson_id = claims.get('voperson_id', '')

    if not sub:
        return render(request, 'login/login.html', {
            "form": AuthenticationForm(),
            "aai_error": "ENVRI-ID did not return a valid identity.",
        })

    username = f"envri-{sub}"
    user, created = User.objects.get_or_create(
        username=username,
        defaults={"email": email, "first_name": display_name[:150]},
    )
    if not created and email and user.email != email:
        user.email = email
        user.save(update_fields=["email"])

    user_profile, _ = UserProfile.objects.get_or_create(
        user=user,
        defaults={
            "user_name": display_name,
            "email": email,
            "RI_name": "",
            "message": "",
        },
    )
    user_profile.envri_sub = sub
    user_profile.voperson_id = voperson_id
    user_profile.idp_name = claims.get('idp_name', '')
    if email:
        user_profile.email = email
    user_profile.save()

    login(request, user, backend='django.contrib.auth.backends.ModelBackend')
    request.session['aai_id_token'] = token.get('id_token', '')
    _establish_session(request, user, user_profile)

    return redirect("users:scheduler")


def logout_view(request):
    id_token = request.session.pop('aai_id_token', '')
    logout(request)
    print("you are in logout view")
    if id_token and aai.is_configured():
        return redirect(aai.build_logout_url(id_token=id_token))
    return redirect("/search")