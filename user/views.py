from django.shortcuts import render,redirect
from django.views import View
from .models import School
from .forms import UserForm,LoginForm,SchoolForm
from django.contrib.messages import error
from django.contrib.auth import authenticate,login,logout

# Create your views here.

class Home(View):
    def get(self,request):
        return render(request,'home.html')

class Register(View):
    def get(self,request):
        forms = UserForm()
        return render(request,'register.html',{'forms':forms})   
    def post(self,request):
        forms = UserForm(request.POST)
        if forms.is_valid():
            forms.save()
        forms = UserForm()   
        return redirect('login') 

class Login(View):
    def get(self,request):
        forms = LoginForm()
        return render(request,'login.html',{'forms':forms})
    
    def post(self,request):
        form = LoginForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            n = data['username']
            p = data['password']
            user = authenticate(username=n,password=p)
            if user:
                login(request,user)
                return redirect('home')
            else:
                error(request,'invalid username or password')
                return render(request,'login.html',{'forms':form})
            
class AddSchool(View):  
    def get(self,request):
        data = SchoolForm()
        return render(request,'addschool.html',{'forms':data})    
    def post(self,request):
        data = SchoolForm(request.POST)
        if data.is_valid():
            data.save()
            return redirect('home')
        return render(request,'addschool.html',{'forms':data})  
    
class ViewSchool(View):
    def get(self,request):
        data = School.objects.all()
        return render(request,'viewschool.html',{'forms':data})  

class DetailSchool(View):
    def get(self,request,id):
        data = School.objects.get(id=id)
        return render(request,'schooldetails.html',{'school':data})       
            
class Logout(View):
    def get(self,request):
        logout(request)
        return redirect('login')
