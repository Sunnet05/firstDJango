from django.db import models
from django.utils import timezone
from django.urls import reverse

# Create your models here.
class Author(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    birth_date = models.DateField(null = True, blank = True)
    country = models.CharField(max_length=50, blank = True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Book(models.Model):
    image = models.ImageField(upload_to="books/", blank=True)
    title = models.CharField(max_length=100)
    pages = models.PositiveIntegerField()
    languages = models.CharField(max_length=50, blank=True)
    categories = models.CharField(max_length=50, blank=True, default="")
    authors = models.ForeignKey(Author, on_delete=models.SET_NULL, null=True, blank=True)
    ranking = models.PositiveIntegerField(default=1, choices=[(i, i) for i in range(1, 6)])
    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('bookDetail', kwargs={'pk': self.pk})

    def filled_stars(self):
        return range(self.ranking)

    def empty_stars(self):
        return range(5 - self.ranking)


class Reading(models.Model):
    book = models.ForeignKey(Book, on_delete=models.PROTECT, related_name="readings")
    date_read = models.DateField(default=timezone.localdate)

    class Meta:
        ordering = ["-date_read"]

    def __str__(self):
        return f"{self.book} ({self.date_read})"