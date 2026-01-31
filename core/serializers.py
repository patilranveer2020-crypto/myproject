from rest_framework import serializers
from .models import Student, Classroom


class ClassroomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Classroom
        fields = ['id', 'name', 'teacher']



class StudentSerializer(serializers.ModelSerializer):

    Classroom = ClassroomSerializer()
    class Meta:
        model = Student
        fields = ['id', 'name', 'age', 'email', 'classroom_name']


    def get_classroom_name(self,obj):
        return obj.classroom.name