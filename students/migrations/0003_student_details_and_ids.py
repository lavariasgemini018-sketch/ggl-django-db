from django.db import migrations, models


def backfill_student_details(apps, schema_editor):
    Student = apps.get_model("students", "Student")
    database = schema_editor.connection.alias
    seen_emails = set()

    for student in Student.objects.using(database).order_by("pk").iterator():
        student.student_id = f"LEGACY-{student.pk}"

        email = (student.email or "").strip().lower()
        if email == "example@example.com" or email in seen_emails or not email:
            student.email = f"student-{student.pk}@example.invalid"
            email = student.email
        seen_emails.add(email)
        student.save(using=database, update_fields=["student_id", "email"])


class Migration(migrations.Migration):
    dependencies = [
        ("students", "0002_student_email"),
    ]

    operations = [
        migrations.RenameField(
            model_name="student",
            old_name="name",
            new_name="first_name",
        ),
        migrations.AddField(
            model_name="student",
            name="middle_name",
            field=models.CharField(blank=True, max_length=100, null=True),
        ),
        migrations.AddField(
            model_name="student",
            name="last_name",
            field=models.CharField(blank=True, default="", max_length=150),
        ),
        migrations.AddField(
            model_name="student",
            name="year_level",
            field=models.IntegerField(default=1),
        ),
        migrations.AddField(
            model_name="student",
            name="student_id",
            field=models.CharField(max_length=20, null=True),
        ),
        migrations.RunPython(backfill_student_details, migrations.RunPython.noop),
        migrations.AlterField(
            model_name="student",
            name="student_id",
            field=models.CharField(max_length=20, unique=True),
        ),
        migrations.AlterField(
            model_name="student",
            name="email",
            field=models.EmailField(default="example@example.com", max_length=254, unique=True),
        ),
    ]
