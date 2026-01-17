from django.urls import path
from .views import ( SignUp,SignIN,SignOut )

urlpatterns = [
    path('signup/',SignUp.as_view(),name='Sign_Up'),
    path('signin/',SignIN.as_view(),name='Sign_In'),
    path('signout/',SignOut.as_view(),name='Sign_Out')
]