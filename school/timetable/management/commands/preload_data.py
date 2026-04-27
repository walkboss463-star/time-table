from django.core.management.base import BaseCommand
from timetable.models import Standard, Division, Subject, Teacher, Timetable, SiteSettings

class Command(BaseCommand):
    help = 'Preloads the database with sample timetable data'

    def handle(self, *args, **kwargs):
        self.stdout.write("Clearing old data...")
        Timetable.objects.all().delete()
        Standard.objects.all().delete()
        Division.objects.all().delete()
        Subject.objects.all().delete()
        Teacher.objects.all().delete()
        SiteSettings.objects.all().delete()

        self.stdout.write("Creating Site Settings...")
        SiteSettings.objects.create(
            show_teacher_name=True,
            show_value=True,
            table_border_style='notebook',
            compact_mode=False
        )

        self.stdout.write("Creating Standards...")
        std1 = Standard.objects.create(name='I', display_order=1)
        std2 = Standard.objects.create(name='II', display_order=2)

        self.stdout.write("Creating Divisions...")
        divA = Division.objects.create(name='A', display_order=1)
        divB = Division.objects.create(name='B', display_order=2)
        divC = Division.objects.create(name='C', display_order=3)

        self.stdout.write("Creating Subjects...")
        maths = Subject.objects.create(name='Mathematics', display_order=1)
        science = Subject.objects.create(name='Science', display_order=2)
        english = Subject.objects.create(name='English', display_order=3)
        history = Subject.objects.create(name='History', display_order=4)

        self.stdout.write("Creating Teachers...")
        t1 = Teacher.objects.create(name='Mr. Smith')
        t2 = Teacher.objects.create(name='Mrs. Johnson')
        t3 = Teacher.objects.create(name='Ms. Davis')

        self.stdout.write("Populating Timetable...")
        
        # Standard I
        # Row 1
        Timetable.objects.create(standard=std1, division=divA, subject=maths, teacher=t1, value='Lecture', order=1)
        Timetable.objects.create(standard=std1, division=divB, subject=english, teacher=t3, value='Lecture', order=1)
        Timetable.objects.create(standard=std1, division=divC, subject=science, teacher=t2, value='Lab', order=1)
        
        # Row 2
        Timetable.objects.create(standard=std1, division=divA, subject=science, teacher=t2, value='Lab', order=2)
        Timetable.objects.create(standard=std1, division=divB, subject=maths, teacher=t1, value='Lecture', order=2)
        Timetable.objects.create(standard=std1, division=divC, subject=history, teacher=t3, value='Lecture', order=2)

        # Standard II
        # Row 1
        Timetable.objects.create(standard=std2, division=divA, subject=history, teacher=t3, value='Lecture', order=1)
        Timetable.objects.create(standard=std2, division=divB, subject=science, teacher=t2, value='Lecture', order=1)

        self.stdout.write(self.style.SUCCESS("Successfully preloaded data!"))
