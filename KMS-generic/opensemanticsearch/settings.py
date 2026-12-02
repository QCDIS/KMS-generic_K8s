"""
Django settings for opensemanticsearch project.

For more information on this file, see
https://docs.djangoproject.com/en/1.6/topics/settings/

For the full list of settings and their values, see
https://docs.djangoproject.com/en/1.6/ref/settings/
"""

# Build paths inside the project like this: os.path.join(BASE_DIR, ...)
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# SECURITY WARNING: keep the secret key used in production secret!
# The previous hardcoded value here was committed to a public repo and must
# be treated as compromised -- rotate it (generate a new SECRET_KEY) and set
# it via the SECRET_KEY env var in every environment. This fallback is only
# for quick local runs and is intentionally obviously-not-for-production.
SECRET_KEY = os.getenv('SECRET_KEY', 'django-insecure-local-dev-only-change-me')
# SECURITY WARNING: don't run with debug turned on in production!
# Default True so this file "just works" for local/dev hosts with no env
# vars set. Staging/prod deployments set DEBUG=False explicitly via env var.
DEBUG = (os.getenv('DEBUG', 'True').lower() == 'true')
ALLOWED_HOSTS = os.getenv(
    'ALLOWED_HOSTS',
    '127.0.0.1,localhost,145.100.135.113,search.envri.eu,search.staging.envri.eu,search-envri.qcdis.org'
).split(',')

CSRF_TRUSTED_ORIGINS = os.getenv(
    'CSRF_TRUSTED_ORIGINS', 'http://127.0.0.1,http://localhost,https://search.staging.envri.eu,https://search-envri.qcdis.org,https://search.envri.eu').split(',')

# TLS terminates at the ingress/reverse proxy, not at this pod/process, so
# Django needs to trust the forwarded scheme to know a request was really
# HTTPS (affects request.is_secure(), build_absolute_uri(), and the AAI
# OAuth callback's redirect_uri construction).
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')

# opensemanticsearch/settings.py, near where DEBUG is defined
if DEBUG:
    os.environ.setdefault("OAUTHLIB_INSECURE_TRANSPORT", "1")
# Application definition

INSTALLED_APPS = (
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'import_export',
    'rest_framework',
    'genericpages',
    'dataset_elastic',
    'notebookSearch',
    'webSearch',
    'webAPI',
    'api.v1',
    'login',
    'register',
    'users',
)

MIDDLEWARE = (
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    # 'django.contrib.auth.middleware.SessionAuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
)

ROOT_URLCONF = 'opensemanticsearch.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

TEMPLATE_DIRS = (
    BASE_DIR + '/templates/',
)

WSGI_APPLICATION = 'opensemanticsearch.wsgi.application'

# Database
# https://docs.djangoproject.com/en/1.6/ref/settings/#databases

if os.path.isfile('my.cnf'):

    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.mysql',
            'OPTIONS': {
                'read_default_file': 'my.cnf',
            },
        }
    }

else:

    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': 'db.sqlite3',
        }
    }

# Internationalization
# https://docs.djangoproject.com/en/1.6/topics/i18n/

LANGUAGE_CODE = 'en-us'
# LANGUAGE_CODE = 'de-de'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_L10N = True

USE_TZ = True

# djangotemplates/djangotemplates/settings.py

# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/1.10/howto/static-files/

# Nafis: Look into this
#base_path = os.environ.get('BASE_PATH').strip()


base_path = "search"
#Original 
STATIC_URL = base_path + '/static/'

# Updated suggested by Miguel
#STATIC_URL = '/' + base_path + '/static/'
#print("static URL", STATIC_URL)


# Add these new lines
STATICFILES_DIRS = (
    os.path.join(BASE_DIR, 'static'),
)
# Nafis: Changed "staticfiles" to "static"
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

DEFAULT_AUTO_FIELD = 'django.db.models.AutoField'

REST_FRAMEWORK = {
    # Use Django's standard `django.contrib.auth` permissions,
    # or allow read-only access for unauthenticated users.
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.DjangoModelPermissionsOrAnonReadOnly'
    ]
}

# File Based
SESSION_ENGINE = "django.contrib.sessions.backends.file"

# Works In Combination With  Current Cache and Database, fairly persistant
SESSION_ENGINE = "django.contrib.sessions.backends.cached_db"

# Cookie Based, Browser Clearing Will lose it.
SESSION_ENGINE = "django.contrib.sessions.backends.signed_cookies"


# -----------------------------------------------------------------------------
# AAI / ENVRI-ID authentication (OpenID Connect via the ENVRI RCIAM / Keycloak
# federation, https://login.staging.envri.eu/federation)
# -----------------------------------------------------------------------------
AAI_ENVRI_ID_ENABLED = os.getenv('AAI_ENVRI_ID_ENABLED', 'True').lower() == 'true'

AAI_ISSUER = os.getenv(
    'AAI_ISSUER', 'https://login.staging.envri.eu/auth/realms/envri')

AAI_AUTHORIZATION_URL = os.getenv(
    'AAI_AUTHORIZATION_URL', AAI_ISSUER + '/protocol/openid-connect/auth')
AAI_TOKEN_URL = os.getenv(
    'AAI_TOKEN_URL', AAI_ISSUER + '/protocol/openid-connect/token')
AAI_USERINFO_URL = os.getenv(
    'AAI_USERINFO_URL', AAI_ISSUER + '/protocol/openid-connect/userinfo')
AAI_LOGOUT_URL = os.getenv(
    'AAI_LOGOUT_URL', AAI_ISSUER + '/protocol/openid-connect/logout')

# SECURITY WARNING: a real client secret was previously hardcoded here and
# committed to a public repo -- treat it as compromised. Rotate it in RCIAM
# and supply the new value only via the AAI_CLIENT_SECRET env var (a
# gitignored local .env file for this host, or the k8s Secret for
# staging/prod). Never hardcode a real value here again.
AAI_CLIENT_ID = os.getenv('AAI_CLIENT_ID', '')
AAI_CLIENT_SECRET = os.getenv('AAI_CLIENT_SECRET', '')

# Defaults point at this host's own known-working deployment
# (search-envri.qcdis.org), so this file still works with zero env vars set
# here. Staging overrides these explicitly via env vars in the k8s
# deployment manifest -- nothing staging-specific needs to live in this file.
AAI_REDIRECT_URI = os.getenv(
    'AAI_REDIRECT_URI',
    'https://search-envri.qcdis.org/search/accounts/aai/callback/')
AAI_POST_LOGOUT_REDIRECT_URI = os.getenv(
    'AAI_POST_LOGOUT_REDIRECT_URI', 'https://search-envri.qcdis.org/search/')

AAI_SCOPES = os.getenv(
    'AAI_SCOPES', 'openid profile email voperson_id entitlements'
).split()

AAI_PKCE_METHOD = os.getenv('AAI_PKCE_METHOD', 'S256')