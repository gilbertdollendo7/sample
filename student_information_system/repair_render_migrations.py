"""Clear stale teacher migration records when sharing Render's default DB."""

import os

os.environ.setdefault(
    'DJANGO_SETTINGS_MODULE', 'student_information_system.settings'
)

import django

django.setup()

from django.db import connections
from django.db.migrations.recorder import MigrationRecorder


connection = connections['default']
tables = set(connection.introspection.table_names())
teacher_table = 'teachers_teacher'

if 'django_migrations' in tables and teacher_table not in tables:
    deleted, _ = MigrationRecorder(connection).migration_qs.filter(
        app='teachers'
    ).delete()
    if deleted:
        print(
            'Removed stale teacher migration records; '
            'the next migrate command will create the missing table.'
        )
