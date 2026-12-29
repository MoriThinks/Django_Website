from django.db import models
from django.contrib.auth.models import User
# Create your models here.


class category(models.Model):
     name = models.CharField(max_length=255)

     def __str__(self):
          return self.name
class Post(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()
    author = models.ForeignKey(User,on_delete=models.SET_NULL,null=True)
    image = models.ImageField(upload_to='blog/',default='blog/default.jpg')
    category = models.ManyToManyField(category)
    #tag
    counted_view = models.IntegerField(default=0)
    status = models.BooleanField(default=False)
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)
    published_date = models.DateTimeField(null=True)
    class Meta:
            ordering = ['-created_date']
            verbose_name = 'nigga'


    def __str__(self):
        return self.title

    def snippets(self):
         return self.content[:100] + '...'

