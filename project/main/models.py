from django.db import models


class Category(models.Model):
    name=models.CharField(max_length=200)

    def __str__(self):
        return self.name

class New(models.Model):
    name = models.CharField(max_length=200)
    text=models.TextField()
    date=models.DateField(blank=True, null=True)
    image=models.ImageField(upload_to='images/', blank=True, null=True)
    views_count = models.IntegerField(default=0)
    category=models.ForeignKey(Category,on_delete=models.CASCADE)

    def __str__(self):
        return self.name




