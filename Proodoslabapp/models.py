from django.db import models

# Create your models here.
SECTOR_CHOICES = [
    ('manufacturing', 'Manufacturing'),
    ('construction', 'Construction'),
    ('transport', 'Transport'),
    ('technology', 'Technology'),
    ('energy', 'Energy'),
    ('other', 'Other'),
]

class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    sector = models.CharField(max_length=50, choices=SECTOR_CHOICES)
    team_members = models.CharField(max_length=300)
    impact_score = models.IntegerField(default=1)
    image = models.ImageField(upload_to='project_images/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.title