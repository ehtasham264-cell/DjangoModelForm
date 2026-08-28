from django.shortcuts import render
from .forms import studentform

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
