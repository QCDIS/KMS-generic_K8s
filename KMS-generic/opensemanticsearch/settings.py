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
#SECRET_KEY = os.environ['SECRET_KEY']
SECRET_KEY = "Y50YaVPJq_JY7By8VdtB7EUBiF4GM1z972l2nH1y9LdLOmVxRu0dAVPglApzX-juvj8"
# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = (os.getenv('DEBUG', 'False').lower() == 'true')
DEBUG = True
#ALLOWED_HOSTS = os.getenv('ALLOWED_HOSTS', '127.0.0.1,localhost,145.100.135.113').split(',')
ALLOWED_HOSTS = ['*']
# CSRF_TRUSTED_ORIGINS = os.getenv(
#     'CSRF_TRUSTED_ORIGINS', 'http://127.0.0.1,http://localhost').split(',')

CSRF_TRUSTED_ORIGINS = os.getenv(
    'CSRF_TRUSTED_ORIGINS', 'http://127.0.0.1,http://localhost,https://search.staging.envri.eu,https://search-envri.qcdis.org,https://search.envri.eu').split(',')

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

AAI_CLIENT_ID = os.getenv('AAI_CLIENT_ID', '36742365-3340-4fba-80b9-efe9ac2e4241')
AAI_CLIENT_SECRET = os.getenv('AAI_CLIENT_SECRET', '01WrWH4MXy78fe2LrXZOUb7mW6S_CutNn6HjbRpgYomWDPn2ha5kcxkeKbhj74p_AeoHc8QyXXz92rnWnHLthtN')

AAI_REDIRECT_URI = os.getenv(
    'AAI_REDIRECT_URI',
    'https://search-envri.qcdis.org/search/accounts/aai/callback/')
AAI_POST_LOGOUT_REDIRECT_URI = os.getenv(
    'AAI_POST_LOGOUT_REDIRECT_URI', 'https://search-envri.qcdis.org/search/')

AAI_SCOPES = os.getenv(
    'AAI_SCOPES', 'openid profile email voperson_id entitlements'
).split()

AAI_PKCE_METHOD = os.getenv('AAI_PKCE_METHOD', 'S256')