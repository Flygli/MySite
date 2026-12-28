from django.db import models

class Ad(models.Model):
    title = models.CharField(max_length=200)
    price = models.PositiveIntegerField()
    description = models.TextField()
    date_of_pub = models.DateTimeField("date published")

    def __str__(self) -> str:
        return self.title
