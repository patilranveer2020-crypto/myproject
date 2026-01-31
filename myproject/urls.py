"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include

from django.contrib.auth import views as auth_views

from core.views import SignupView
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework import routers
from core.views import StudentViewSet
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)



router = routers.DefaultRouter()
router.register(r'students', StudentViewSet,basename='student')


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
   
    path('login/',auth_views.LoginView.as_view(template_name='core/login.html'), name='login'),
    path('logout/',auth_views.LogoutView.as_view(), name='logout'),
    path('signup', SignupView.as_view(),name ='signup'),
    path('api/token', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    
   
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

   
]

urlpatterns += router.urls
