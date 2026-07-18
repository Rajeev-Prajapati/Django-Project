from django.db import models

# Create your models here.

class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class TaskManager(BaseModel):
    task_name = models.CharField(max_length=150)
    is_completed = models.BooleanField(default=False)


class Person(BaseModel):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    age = models.IntegerField()
    address = models.TextField(null=True, blank=True)
    phone_number = models.CharField(max_length=20)

    class Meta:
        verbose_name = "Person"
        verbose_name_plural = "People"
        db_table = "person"
        ordering = ['name']

    def __str__(self):
        return f"Person : {self.name} | Age : {self.age} | Email : {self.email}"
    

class Company(BaseModel):
    name = models.CharField(max_length=100)
    address = models.TextField()

    class Meta:
        verbose_name = "Company"
        verbose_name_plural = "Companies"

    def __str__(self):
        return f"company : {self.name} | address : {self.address}"


class Department(BaseModel):
    name = models.CharField(max_length=100)
    tags = models.CharField(max_length=100, null=True, blank=True)

    def __str__(self):
        return f"Department : {self.name}"


class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    age = models.IntegerField()
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    city = models.CharField(max_length=100)
    joining_date = models.DateField()
    is_active = models.BooleanField(default=True)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, related_name="employees")

    def __str__(self):
        return f"Employee : {self.name} | Department :{self.department.name}"
    

class User(BaseModel):
    username = models.CharField(max_length=100)
    email = models.EmailField()
    password = models.CharField(max_length=100)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)

    def __str__(self):
        return f"User : {self.username}"


class Skills(BaseModel):
    name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return f"Skill : {self.name}, Description : {self.description}"
