from django.db import models

class StudentMarks(models.Model):
    Student_RollNo = models.IntegerField()
    Student_Name = models.CharField(max_length=50)
    Telugu_Marks = models.IntegerField()
    English_Marks = models.IntegerField()
    Hindi_Marks = models.IntegerField()
    Maths_Marks = models.IntegerField()
    Science_Marks = models.IntegerField()
    Social_Marks = models.IntegerField()
    

