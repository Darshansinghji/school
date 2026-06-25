from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from election.models import Election, Candidate, ElectionSettings


class Command(BaseCommand):
    help = "Creates a superuser (if missing) and seeds default election candidates (if missing)."

    def handle(self, *args, **options):
        # --- Create superuser if it doesn't exist ---
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@school.com', 'admin123')
            self.stdout.write(self.style.SUCCESS('Superuser "admin" created (password: admin123)'))
        else:
            self.stdout.write('Superuser "admin" already exists, skipping.')

        # --- Ensure election settings row exists ---
        ElectionSettings.get_settings()

        # --- Seed elections + candidates only if no elections exist yet ---
        if Election.objects.exists():
            self.stdout.write('Elections already exist, skipping candidate seeding.')
            return

        head_boy = Election.objects.create(name='Head Boy', group='school', order=1)
        head_girl = Election.objects.create(name='Head Girl', group='school', order=2)
        agni = Election.objects.create(name='House Captain', group='agni', order=1)
        vayu = Election.objects.create(name='House Captain', group='vayu', order=1)
        jal = Election.objects.create(name='House Captain', group='jal', order=1)
        prithvi = Election.objects.create(name='House Captain', group='prithvi', order=1)

        for n in ['Mehul Suthar', 'Mihirsingh', 'Kunj Mori', 'Himanshu']:
            Candidate.objects.create(name=n, election=head_boy)
        for n in ['Mahi Kanojiya', 'Drashti Mistri']:
            Candidate.objects.create(name=n, election=head_girl)
        for n in ['Jinal Parmar', 'Rishva Gohil']:
            Candidate.objects.create(name=n, election=agni)
        for n in ['Samreet Kaur', 'Zoya Khan']:
            Candidate.objects.create(name=n, election=vayu)
        for n in ['Aryan Sharma', 'Anjali Sindha']:
            Candidate.objects.create(name=n, election=jal)
        for n in ['Nancy Gupta', 'Nandini Rathod']:
            Candidate.objects.create(name=n, election=prithvi)

        self.stdout.write(self.style.SUCCESS('Elections and candidates seeded successfully!'))
