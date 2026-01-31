from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.views.generic import DeleteView
from django.views.generic import ListView,CreateView,UpdateView,DeleteView
from django.urls import reverse_lazy
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .serializers import StudentSerializer
from .forms import StudentForm
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import SignupForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.contrib.auth.mixins import UserPassesTestMixin
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.contrib.auth import login, authenticate
from .forms import  EmailLoginForm
#from django.http import HttpResponse

def email_login(request):
 form = EmailLoginForm(request, data=request.POST or None)
 if form.is_valid():
        user = form.get_user()
        login(request, user)
        return redirect('dashboard')
 return render(request, 'core/login.html', {'form': form})

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ['name','email']
    ordering_fields = ['age','name']

class StudentDeleteView(UserPassesTestMixin, DeleteView):
    model = Student
    success_url = reverse_lazy('student_list')

    def test_func(self):
        return self.request.user.is_staff

class SignupView(SuccessMessageMixin, CreateView):
    form_class = SignupForm
    template_name = 'core/Signup.html'
    success_url = reverse_lazy('login')
    success_message = "Account created Successfully. Please Login"


class SignuForm(UserCreationForm):
    class meta:
        model = User
        fields = ('username', 'password1', 'password2')

@api_view(['GET', 'POST']) 
def student_list_api(request):
     if request.method == 'GET':
      students = Student.objects.all()
      serializer = StudentSerializer(students, many=True)
      return Response(serializer.data)
     
     if request.method == 'POST':
         serializer = StudentSerializer(students, many= True)
         if serializer.is_valid():
             serializer.save()
             return Response(serializer.data)
         return Response(serializer.errors)

 


class StudentListView(LoginRequiredMixin, ListView):
    model = Student
    template_name = 'core/student_list.html'
    context_object_name = 'students'


class StudentCreateView(PermissionRequiredMixin,SuccessMessageMixin,CreateView):
        model = Student
        form_class = StudentForm
        #fields = ['name', 'age', 'email','classroom']
        template_name = 'core/add_student.html'
        success_url = reverse_lazy('student_list')
        success_message = "student added Successfully"

        permission_required = 'core.add_student'
    
        

class StudentUpdateView(PermissionRequiredMixin,SuccessMessageMixin,UpdateView):
        model = Student
        form_class = StudentForm
        #fields = ['name', 'age', 'email']
        template_name = 'core/edit_student.html'
        success_url = reverse_lazy('student_list')
        success_message = "student updated succesfully"
        permission_required = 'core.can_promote_student'

class StudentDeleteView(PermissionRequiredMixin,SuccessMessageMixin,DeleteView):
    model = Student
    template_name = 'core/delete_student.html'
    success_url = reverse_lazy('student_list')
    permission_required = 'core.delete' \
    '_student'
   
def signup(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        password2 = request.POST['password2']

        if password != password2:
           messages.error(request, 'password does not match')
           return redirect('signup')
        
        if User.objects.filter(username=username).exists():
          messages.error(request, 'user already exits')
          return redirect('signup')
        

        user = user.objects.create_user(
            username = username,
            password = password,
        )

        user(request,user)
        messages.success(request, "Account created succesfully")
        messages.error(request, "Something Went Wrong")
        return redirect('student_list')
    
    return render(request, 'core/signup.html')

        
    
    