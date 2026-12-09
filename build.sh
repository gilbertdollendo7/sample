#!/usr/bin/env bash
set -o errexit

pip install -r requirements.txt
python student_information_system/manage.py collectstatic --no-input
python student_information_system/manage.py migrate --database=default

# Earlier deployments may have recorded teacher migrations in the shared
# database without creating the teacher table. Remove those stale records
# only when that table is absent, then let Django apply them on the default DB.
if [ -z "${TEACHER_DB_NAME:-}" ]; then
    python student_information_system/repair_render_migrations.py
    python student_information_system/manage.py migrate --database=default
else
    python student_information_system/manage.py migrate --database=teachers
fi
