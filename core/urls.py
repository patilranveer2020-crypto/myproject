from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token
from core import views
from .views import(
    StudentListView,
    StudentCreateView,
    StudentUpdateView,
    StudentDeleteView
)


urlpatterns = [
    path('api/student',views.student_list_api, name = 'student_list_api'),
    path('', StudentListView.as_view(), name='student_list'),
    path('add-student', StudentCreateView.as_view(), name = 'add_student'),
    path('edit-student/<int:pk>/' , StudentUpdateView.as_view(), name = 'edit_student'),
    path('delete_student/<int:pk>/' , StudentDeleteView.as_view(), name = 'delete_student'),
    path('signup/', views.signup, name= 'signup'),
    
]
