"""
WSGI config for myproject project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.2/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')

application = get_wsgi_application()
import django
from django.contrib.auth import get_user_model

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()

User = get_user_model()

# if not User.objects.filter(username=os.environ.get('DJANGO_SUPERUSER_USERNAME')).exists():
#     User.objects.create_superuser(
#         username=os.environ.get('DJANGO_SUPERUSER_USERNAME'),
#         email=os.environ.get('DJANGO_SUPERUSER_EMAIL'),
#         password=os.environ.get('DJANGO_SUPERUSER_PASSWORD')
#     )
