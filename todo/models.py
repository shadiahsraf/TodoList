from django.db import models
from django.contrib.auth.models import User

class TodoItem(models.Model):
    IMPORTANCE_CHOICES = [
        ('L', 'Low'),
        ('M', 'Medium'),
        ('H', 'High'),
        ('C', 'Critical'),
    ]
    TAG_CHOICES = [
        ('📚', 'Study'),
        ('💼', 'Work'),
        ('🏠', 'Home'),
        ('❤️', 'Personal'),
        ('💪', 'Fitness'),
        ('💤', 'Rest'),
    ]
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    importance = models.CharField(max_length=1, choices=IMPORTANCE_CHOICES, default='L')
    due_date = models.DateField(null=True, blank=True)  
    tags = models.CharField(max_length=10, choices=TAG_CHOICES, blank=True)  
    updated_at = models.DateTimeField(auto_now=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE,null=True, blank=True)

    def __str__(self):
        return self.title
    class Meta:
        ordering = ['-completed']
