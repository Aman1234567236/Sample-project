from django.shortcuts import render
from django.views import View

# Create your views here.
class task(View):
    def get(self,request):
        return render(request, 'task.html')
    
class Table(View):
    def get(self,request):
        return render(request,'table.html')
    
class login(View):
    def get(self,request):
        return render(request,'login.html')

class login2(View):
    def get(self,request):
        return render(request,'login2.html')
class login3(View):
    def get(self,request):
        return render(request,'login3.html')
class login4(View):
    def get(self,request):
        return render(request,'login4.html')
    
class login5(View):
    def get(self,request):
        return render(request,'login5.html')
    
class timetable(View):
    def get(self,request):
        return render(request,'timetable.html')

class page(View):
    def get(self,request):
        return render(request,'page.html')
    
class webpage(View):
    def get(self,request):
        return render(request,'webpage.html')
    
class zindex(View):
    def get(self,request):
        return render(request,'zindex.html')
    
class form(View):
    def get(self,request):
        return render(request,"form.html")
    
class employee(View):
    def get(self,request):
        return render(request,"employee.html")
    
class staff(View):
    def get(self,request):
        return render(request,'staff.html')
