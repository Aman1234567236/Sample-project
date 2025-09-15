from django.forms import ModelForm

from SambleProjectApp.models import *


class studentform (ModelForm):
    class Meta:
        model=StudentModel
        fields=['Fullname','Place','Post','Department','Phone','Email','Image']


class EmployeeModel(ModelForm):
    class Meta:
        model=EmployeeModel
        fields=['Fullname','Place','Post','Phone','Gender','Email','Image','Employeeid',]

class StaffModel(ModelForm):
    class Meta:
        mode=StaffModel
        fields=['fullname','Email','phone','gender','Department','Designation','Address','staffID']