from django.shortcuts import render,redirect
from django.views import View
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate,login,logout
from django.http import HttpResponse

# Create your views here.
class SignUp(View):
    template_name = 'Auth_App/Sign_Up.html'

    def get(self,request):
        form = UserCreationForm()
        context = {'form':form}
        return render(request,self.template_name,context)
    
    def post(self,request):
        form = UserCreationForm(request.POST)
        if(form.is_valid()):
            form.save()
            return redirect('Sign_In')
        return HttpResponse("Error Occur While Creating User")
    

class SignIN(View):
    template_name = 'Auth_App/Sign_In.html'

    def get(self,request):
        context = {}
        return render(request,self.template_name,context)
    
    def post(self,request):
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(username=username,password=password)
        if user is not None:
            login(request,user)
            return redirect('Show_Student')
        return redirect('Sign_Up')
    

class SignOut(View):
    def get(self,request):
        logout(request)
        return redirect('Sign_In')


