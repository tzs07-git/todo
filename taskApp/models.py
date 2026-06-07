from django.db import models

# Create your models here.
class todoModel(models.Model):
    STATUS_TYPE=[
        ('done' , 'Done'),
        ('not_done', 'Not Done'),
    ]
    todoNum = models.PositiveIntegerField(null=True)
    todoName = models.CharField(max_length=200, null=True)
    todoComplete = models.CharField(choices=STATUS_TYPE,max_length=30,null=True)

    def __str__(self):
        return f'{self.todoName}'

    
