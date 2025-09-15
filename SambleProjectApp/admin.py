from django.contrib import admin

from SambleProjectApp.models import *

# Register your models here.

admin.site.register(LoginModel)
admin.site.register(StudentModel)
admin.site.register(EmployeeModel)
admin.site.register(StaffModel)

