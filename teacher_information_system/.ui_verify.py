import os
os.environ['DJANGO_SETTINGS_MODULE'] = 'teacher_information_system.settings'
import django
django.setup()
from django.test import Client
client = Client()
for path in ['/', '/teachers/list/', '/teachers/']:
    response = client.get(path, HTTP_HOST='127.0.0.1')
    print(path, response.status_code)
