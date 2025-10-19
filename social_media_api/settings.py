import os
from pathlib import Path
import sys # <-- NEW IMPORT

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# CRITICAL FIX: Add the project's root directory (where manage.py is) 
# to the Python system path so local apps can be found (Fixes ModuleNotFoundError).
sys.path.insert(0, str(BASE_DIR))


# --- CORE SECURITY AND DEBUG SETTINGS ---

# WARNING: Keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-k%^e29+q7_g=^r*q8+y@)s6@&3@+c!52d#_!05&i5_t&c$j#s'

# WARNING: Don't run with debug turned on in production!
DEBUG = True

ALLOWED_HOSTS = []


# --- APPLICATION DEFINITION ---

INSTALLED_APPS = [
    # 1. CORE DJANGO APPS (REQUIRED for Admin, Sessions, Auth, Messages)
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # 2. THIRD-PARTY APPS
    'rest_framework',
    'djoser',
    # 'rest_framework_simplejwt', # Uncomment if you install and use Simple JWT

      # 3. LOCAL APPS
    'accounts',
    'profiles', 
    'posts',    # <--- MUST BE HERE
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware', # Fixes E410
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware', # Fixes E408
    'django.contrib.messages.middleware.MessageMiddleware', # Fixes E409
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'social_media_api.urls'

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

WSGI_APPLICATION = 'social_media_api.wsgi.application'


# --- DATABASE ---
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# --- CUSTOM USER MODEL ---
# Tells Django to use your custom user model defined in the accounts app
AUTH_USER_MODEL = 'accounts.User'


# --- PASSWORD VALIDATION ---
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',},
]


# --- API SETTINGS (DRF & DJOSER) ---

REST_FRAMEWORK = {
    # We enforce authentication by default for all views
    'DEFAULT_PERMISSION_CLASSES': (
        'rest_framework.permissions.IsAuthenticated',
    ),
    # Use JWT authentication if you plan to implement it
    # 'DEFAULT_AUTHENTICATION_CLASSES': (
    #       'rest_framework_simplejwt.authentication.JWTAuthentication',
    # )
}

DJOSER = {
    # Specify the field Django should use for user ID
    'USER_ID_FIELD': 'id',
    
    # Require re-typing passwords for creation and reset confirmation
    'USER_CREATE_PASSWORD_RETYPE': True,
    'PASSWORD_RESET_CONFIRM_RETYPE': True,
    
    # Configure serializers (assuming you have created these)
    'SERIALIZERS': {
        'user_create': 'accounts.serializers.UserCreateSerializer',
        'user': 'accounts.serializers.UserSerializer',
    },
    
    # URLs for email confirmation/password reset (update these with your frontend routes)
    'ACTIVATION_URL': 'api/auth/activate/{uid}/{token}',
    'PASSWORD_RESET_CONFIRM_URL': 'api/auth/password/reset/confirm/{uid}/{token}',

    # We do not use Djoser's default Token model; we rely on session/JWT
    'TOKEN_MODEL': None, 
}


# --- INTERNATIONALIZATION & STATIC FILES ---
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

STATIC_URL = 'static/'

# Default primary key field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
