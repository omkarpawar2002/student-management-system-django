from django.urls import path
from .views import ( AddStudent,ShowStudent,UpdateStudent,DeleteStudent )

urlpatterns = [
    path('add_stu/',AddStudent.as_view(),name='Add_Student'),
    path('show_stu/',ShowStudent.as_view(),name='Show_Student'),
    path('update_stu/<int:pk>/',UpdateStudent.as_view(),name='Update_Student'),
    path('delete_stu/<int:pk>/',DeleteStudent.as_view(),name='Delete_Student')
]