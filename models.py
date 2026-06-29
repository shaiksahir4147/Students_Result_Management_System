from django.db import models

class Student(models.Model):
    name = models.CharField(max_length = 100)
    roll_number = models.CharField(primary_key= True,max_length = 20, unique = True)
    email = models.EmailField(unique = True)
    department = models.CharField(max_length = 50)
    semester = models.IntegerField()

    def __str__(self):
        return self.name
    
class Subject(models.Model):
    subject_code = models.CharField(max_length = 20, unique = True)
    subject_name = models.CharField(max_length = 50)
    max_marks = models.IntegerField(default = 100)

    def __str__(self):
        return self.subject_name

class Result(models.Model):
    student = models.ForeignKey(Student, on_delete = models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete = models.CASCADE)

    marks = models.IntegerField()

    class Meta:
        unique_together = ('student', 'subject')

    def __str__(self):
        return f"{self.student.name}-{self.subject.subject_name}"