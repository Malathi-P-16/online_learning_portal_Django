"""WSGI config for online_learning_portal project."""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'online_learning_portal.settings')

application = get_wsgi_application()
