from django.shortcuts import render, redirect
from .form import Studentform

# Create your views here.
# def Dashboard(request):
#     	return render(request, 'student')
    	
def Student_create(request):
	if request.method == "POST":
		form = Studentform(request.POST)
		if form.is_valid():
			form.save()
			return redirect("Student:createStudent")
	else:
		form = Studentform()
	return render(request, "MyRecords/Student.html", {"form": form})