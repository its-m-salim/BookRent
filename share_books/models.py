from django.db import models
from accounts.models import User




class Category(models.Model):
    name = models.CharField(max_length=150)


class Book(models.Model):

    BOOK_STATUS = [
        ("own", "Own book"),
        ('borrowed', "Borrowed book")
    ]

    title = models.CharField(max_length=150)
    caption = models.TextField(null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    author = models.CharField(max_length=200)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    release_date = models.DateField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=BOOK_STATUS, default='own')




class Requests(models.Model):

    STATUSES = [
        ('pending', "В очереди"),
        ("accepted", "Одобрено"),
        ('rejected', "Отказано")
    ]

    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    caption = models.TextField()
    status = models.CharField(max_length=50, choices=STATUSES, default='pending')
    due_date = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    accepted_at = models.DateField(null=True, blank=True)
