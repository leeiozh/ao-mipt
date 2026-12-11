"""Обновляет Положение и Регламент в БД, если там осталась старая шапка приказа."""

from django.db import migrations


def forwards(apps, schema_editor):
    from apps.core.legal_templates import LEGAL_PAGES

    Page = apps.get_model("content", "Page")
    for slug, title, body in LEGAL_PAGES:
        Page.objects.filter(
            slug=slug,
            body__contains="от «___» ________ 2026 г. № ________",
        ).update(title=title, body=body)


class Migration(migrations.Migration):
    dependencies = [
        ("content", "0026_statute_and_regulations_pages"),
    ]

    operations = [
        migrations.RunPython(forwards, migrations.RunPython.noop),
    ]
