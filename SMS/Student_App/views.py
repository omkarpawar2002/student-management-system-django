from django.shortcuts import render,redirect
from django.views import View
from .forms import StudentForm
from .models import Student
from django.http import HttpResponse
from django.contrib.auth.mixins import LoginRequiredMixin

# Create your views here.
class AddStudent(LoginRequiredMixin,View):
    template_name = 'Student_App/Add_Student.html'
    login_url = 'Sign_In'

    def get(self,request):
        form = StudentForm()
        context = {'form':form}
        return render(request,self.template_name,context)
    
    def post(self,request):
        form = StudentForm(request.POST)
        if(form.is_valid()):
            form.save()
            return redirect('Show_Student')
        return HttpResponse("Error Occur While Creating Record")


class ShowStudent(LoginRequiredMixin,View):
    template_name = 'Student_App/Show_Student.html'
    login_url = 'Sign_In'

    def get(self,request):
        objs = Student.objects.all()
        context = {'records':objs}
        return render(request,self.template_name,context)
    

class UpdateStudent(View):
    template_name = 'Student_App/Update_Student.html'
    
    def get(self,request,pk):
        obj = Student.objects.get(stu_id=pk)
        form = StudentForm(instance=obj)
        if obj is not None:
            context = {'form':form}
            return render(request,self.template_name,context)
        return HttpResponse("Error While Updating Records")

    def post(self,request,pk):
        obj = Student.objects.get(stu_id=pk)
        form = StudentForm(request.POST,instance=obj)
        if(form.is_valid()):
            form.save()
            return redirect('Show_Student')
        return HttpResponse("Error Occur While Updating Records")
    

class DeleteStudent(View):
    template_name = 'Student_App/Delete_Student.html'
    
    def get(self,request,pk):
        obj = Student.objects.get(stu_id=pk)
        if obj is not None:
            context = {'obj':obj}
            return render(request,self.template_name,context)
        return HttpResponse("Object Not Found For Deleting")
    
    def post(self,request,pk):
        obj = Student.objects.get(stu_id=pk)
        if obj is not None:
            if(request.method == 'POST'):
                obj.delete()
                return redirect('Show_Student')
        return HttpResponse("Error Occurs While Deleting Records")