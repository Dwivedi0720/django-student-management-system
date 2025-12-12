from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Student

# Create your views here.
def insert(request):
    if request.method=='GET':
        return render(request,'insert.html')
    elif request.method=='POST':
        name=request.POST.get('name')
        age=request.POST.get('age')

        Student.objects.create(name=name,age=age)
        return redirect('get')
    return HttpResponse("invalid request")

def delete(request,id):
    Student.objects.get(id=id).delete()
    return redirect('get')

def get_data(request):
    data = Student.objects.all()
    return render(request, 'get_data.html', {'info': data})


def update(request,id):
    data=Student.objects.get(id=id)
    if request.method=='POST':
        name=request.POST.get('name')
        age=request.POST.get('age')
        data.name=name
        data.age=age
        data.save()
        return redirect('get')
    return render(request,'update.html',{'info':data})
        