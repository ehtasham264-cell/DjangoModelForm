from django.shortcuts import render,get_object_or_404,redirect
from .forms import studentform
from.models import student

# Create your views here.
def student_create(request):
    form=studentform()
    if request.method=="POST":
        form=studentform(request.POST)
        if form.is_valid():
            form.save()
            return render(request,'student_success.html')
    else:
         form=studentform()
    return render(request,'student.html',{'form':form})

def student_list(request):
    stu = student.objects.all()
    return render(request,'student_list.html',{'stu':stu})

def student_details(request,pk):
    details=get_object_or_404(student,pk=pk)
    return render(request,'student_details.html',{'details':details})

def student_edit(request,pk):
    stu=get_object_or_404(student,pk=pk)
    if request.method=="POST":
        form=studentform(request.POST,instance=stu)
        if form.is_valid():
            form.save()
            return redirect('student_list.html')
    else:
        form=studentform(instance=stu)
        return render(request,'student.html',{'form':form})

def student_delete(request,pk):
    stu=get_object_or_404(student,pk=pk)
    if request.method=="POST":
        stu.delete()
        return redirect('student_list')
    return render(request,'confirm.html')      
