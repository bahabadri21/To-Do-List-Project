from django.db import models
from django.utils import timezone

# Create your models here.


class Category(models.Model):
    """Modèle pour les catégories de tâches"""
    name = models.CharField(max_length=50, unique=True)
    color = models.CharField(max_length=7, default='#007bff')  # Couleur hex
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Category"
        verbose_name_plural = "Categories"
        ordering = ['name']

    def __str__(self):
        return self.name


class Task(models.Model):

    task_name = models.CharField(max_length=200)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name='tasks')
    due_date = models.DateTimeField(null=True, blank=True)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = ("Task")
        verbose_name_plural = ("Tasks")
        ordering = ['-created_at']

    def __str__(self):
        return self.task_name
    
    def is_overdue(self):
        """Vérifie si la tâche est en retard"""
        if self.due_date and not self.completed:
            return self.due_date < timezone.now()
        return False

  