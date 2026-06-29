from django.db.models import Avg, Sum, Count

from rest_framework import generics
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Student, Subject, Result
from .serializers import StudentSerializer, SubjectSerializer, ResultSerializer

class StudentListCreateView(generics.ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

class StudentDetails(generics.RetrieveUpdateDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

class SubjectListCreate(generics.ListCreateAPIView):
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer

class SubjectDetails(generics.RetrieveUpdateDestroyAPIView):
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer

class StudentResult(APIView):
    def get(self, request, student_id):
        student = Student.objects.get(roll_number=student_id)

        results = Result.objects.filter(student=student)

        serializer = ResultSerializer(results, many = True) 

        total = results.aggregate(Sum('marks'))['marks__sum']

        average = results.aggregate(Avg('marks'))['marks__avg']

        return Response({
            'student':student.name,
            'roll_number': student.roll_number,
            'subjects': serializer.data,
            'total_marks': total,
            'average_Marks': average
        })
    
class RankList(APIView):
    def get(self, request):
        ranking = Student.objects.annotate(
            total_marks = Sum('result__marks'),
            subjects = Count('result')
        ).order_by('-total_marks')
        data =[]
        rank =1
        for student in ranking:
            data.append({
                'rank': rank,
                'name': student.name,
                'roll_number': student.roll_number,
                'total_marks': student.total_marks,
                'subjects' : student.subjects
            })
            rank+=1
        return Response(data)