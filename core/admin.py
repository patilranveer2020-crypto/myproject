from django.contrib import admin
from .models import Student,Classroom
from django.contrib.auth.admin import UserAdmin
from .models import User


#admin.site.register(Student)
# Register your models here.

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    model = User
   
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'age', 'email','classroom')
    search_fields = ('name', 'email')
    list_filter = ('age',)


@admin.register(Classroom)
class ClassroomAdmin(admin.ModelAdmin):
    list_display = ('name',)


class StudentAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return request.user.has_perm('core.add_student')
    
    def has_change_permission(self, request, obj = None):
        return request.user.has_perm('core.change_student')
    
    def has_delete_permission(self, request, obj = None):
        return request.user.has_perm('core.delete_student')
    

#admin.site.register(Student, StudentAdmin)
        
     