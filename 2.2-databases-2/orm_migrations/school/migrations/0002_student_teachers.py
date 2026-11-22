from django.db import migrations, models
import django.db.models.deletion


def copy_teacher_links(apps, schema_editor):
    Student = apps.get_model('school', 'Student')
    through = Student.teachers.through
    db_alias = schema_editor.connection.alias
    links = Student.objects.using(db_alias).values_list('id', 'teacher_id')
    through.objects.using(db_alias).bulk_create(
        [through(student_id=student_id, teacher_id=teacher_id) for student_id, teacher_id in links]
    )


class Migration(migrations.Migration):
    dependencies = [('school', '0001_initial')]

    operations = [
        migrations.AddField(
            model_name='student',
            name='teachers',
            field=models.ManyToManyField(related_name='students', to='school.Teacher'),
        ),
        migrations.RunPython(copy_teacher_links, migrations.RunPython.noop),
        migrations.RemoveField(model_name='student', name='teacher'),
    ]
