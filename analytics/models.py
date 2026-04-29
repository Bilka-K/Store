from django.db import models

class LogEntry(models.Model):
    ACTION_CHOICES = [('view', 'View'), ('buy', 'Buy')]
    
    user_id = models.CharField(max_length=50)
    product_name = models.CharField(max_length=100)
    action = models.CharField(max_length=10, choices=ACTION_CHOICES)
    price = models.IntegerField()

    def __str__(self):
        return f"{self.user_id} - {self.product_name} ({self.action})"