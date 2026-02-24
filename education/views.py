from django.shortcuts import render,redirect,get_object_or_404
# Create your views here.
from django.contrib import messages
from . forms import EducationForm
from . models import Education



def education_create(request):
    if request.method == 'POST':
        form = EducationForm(request.POST,request.FILES)
        if form.is_valid():
            education = form.save()
            messages.success(request,"Education record created succesfully!")
            return redirect("education_preview",pk=education.pk)
    
    else:
        form = EducationForm()

    return render(request,"education.html",{"form":form})


def education_preview(request,pk):
    education = get_object_or_404(Education,pk=pk)
    return render(request,"preview.html",{"education":education})


def education_update(request,pk):
    education = get_object_or_404(Education,pk=pk)
    if request.method == "POST":
        form = EducationForm(request.POST,request.FILES,instance = education)
        if form.is_valid():
                form.save()
                return redirect("education_preview",pk=education.pk)
    else:
           form=EducationForm(instance=education)

    return render(request,"education.html",{"form":form})

        
