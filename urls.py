
from django.urls import path 

from results.views import *

urlpatterns = [
    path(
        'students/',
        StudentListCreateView.as_view(),
        name = 'student-list-create'
    ),
    path(
        'students/<int:pk>/',
         StudentDetails.as_view(),
         name = 'Student-Details'
    ),
    path(
        'subject/',
        SubjectListCreate.as_view(),
        name = 'subject-list-create'
    ),
    path(
        'results/',
        StudentResult.as_view(),
        name = 'student-result'
    ),
    path(
        'student-result/<int:roll_number>/',
        StudentResult.as_view(),
        name = 'student-result'
    ),
    path(
        'rank-List/',
        RankList.as_view()
    ),
         
]
