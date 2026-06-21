from django.contrib import admin
from app.models import StudentMarks 

class StudentMarksAdmin(admin.ModelAdmin):
    list_display = ['Student_RollNo','Student_Name','Telugu_Marks','English_Marks','Hindi_Marks','Maths_Marks','Science_Marks','Social_Marks']
admin.site.register(StudentMarks,StudentMarksAdmin)
