import datetime
from django.db import models

# Create your models here.


class Notes(models.Model):
    title = models.CharField(max_length=200)
    Date = models.DateTimeField( default = datetime.datetime.now())
    content = models.TextField()