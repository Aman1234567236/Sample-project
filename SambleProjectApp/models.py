from django.db import models

# Create your models here.
class LoginModel(models.Model):
    username=models.CharField(max_length=100,null=True,blank=True)
    password=models.CharField(max_length=100,null=True,blank=True)
    usertype=models.CharField(max_length=100,null=True,blank=True)
    




class StudentModel(models.Model):
    Fullname=models.CharField(max_length=100,null=True,blank=True)
    Place=models.CharField(max_length=100,null=True,blank=True)
    Post=models.CharField(max_length=100,null=True,blank=True)
    Department=models.CharField(max_length=100,null=True,blank=True)
    Phone=models.IntegerField(null=True,blank=True)
    Email=models.CharField(max_length=100,null=True,blank=True)
    Image=models.FileField(upload_to='profile/',null=True,blank=True)
    loginid=models.ForeignKey(LoginModel,on_delete=models.CASCADE,null=True,blank=True)


class EmployeeModel(models.Model):
    Fullname=models.CharField(max_length=100,null=True,blank=True)
    Place=models.CharField(max_length=100,null=True,blank=True)
    Post=models.CharField(max_length=100,null=True,blank=True)
    Phone=models.IntegerField(null=True,blank=True)
    Gender=models.CharField(max_length=100,null=True,blank=True)
    Email=models.CharField(max_length=100,null=True,blank=True)
    Image=models.CharField(max_length=100,null=True,blank=True)
    Employeeid=models.FileField(upload_to='employe_id/',null=True,blank=True)
    loginid=models.ForeignKey(LoginModel,on_delete=models.CASCADE,null=True,blank=True)


class StaffModel(models.Model):
    fullname=models.CharField(max_length=100,null=True,blank=True)
    Email=models.CharField(max_length=100,null=True,blank=True)
    phone=models.IntegerField(null=True,blank=True) 
    gender=models.CharField(max_length=100,null=True,blank=True)
    Department=models.CharField(max_length=100,null=True,blank=True)
    Designation=models.CharField(max_length=100,null=True,blank=True)
    Address=models.CharField(max_length=100,null=True,blank=True)
    staffID=models.FileField(upload_to='staff',null=True,blank=True)
    loginid=models.ForeignKey(LoginModel,on_delete=models.CASCADE,null=True,blank=True)










    
