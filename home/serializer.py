from rest_framework import serializers
from .models import *


class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = ['id', 'name', 'tags','created_at']
    

class EmployeeSerializer(serializers.ModelSerializer):
    salary_before_tax = serializers.SerializerMethodField()
    department = DepartmentSerializer(read_only=True)

    class Meta:
        model = Employee
        fields = '__all__'

    def get_salary_before_tax(self, employee):
        return float(employee.salary) * 0.10  # Example calculation, replace with actual logic


class SkillsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skills
        fields = ['id', 'name', 'description', 'created_at']



class CreateEmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = ['name', 'email', 'age', 'salary', 'city', 'joining_date', 'is_active', 'department']

    def validate_age(self, value):
        if value < 18:
            raise serializers.ValidationError("Age must be at least 18.")
        return value