from django.db import models
from django.contrib.auth.models import  User
from django.utils.text import slugify


# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Tag(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class Post(models.Model):
    STATUS_CHOICES  = (('draft','Draft'),
                       ('published','Published'),
                       )

    title = models.CharField(max_length=200)
    slug = models.SlugField(blank=True, unique=True)
    author = models.ForeignKey(User,on_delete=models.CASCADE)

    category = models.ForeignKey(Category,on_delete=models.SET_NULL,null=True)
    tags = models.ManyToManyField(Tag,blank=True)

    content = models.TextField()
    featured_image = models.ImageField(upload_to='posts/',blank=True,null=True)

    status = models.CharField(max_length=10,choices=STATUS_CHOICES,default='draft')
    publish_date = models.DateTimeField(blank=True,null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args,**kwargs):
        if not self.slug:
            self.slug = slugify(self.title)

        super().save(*args,**kwargs)

    def __str__(self):
        return self.title