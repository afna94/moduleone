from django.db import models

# Create your models here.


from django.db import models

class Leaf(models.Model):
    name = models.CharField(max_length=100)
    color = models.CharField(max_length=50)
    size = models.IntegerField()
    is_healthy = models.BooleanField(default=True)

    def __str__(self):
        return self.name
