from django.shortcuts import render,redirect
from app1.forms import PatientForm,DoctonForm,RegistrationForm
from app1.models import Patient,Doctor,Appointment
from django.http import HttpResponse
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
# Create your views here.

def index_view(req):
    return render(req,"index.html")

@login_required
def homepage(req):
    return render(req,"base.html")   


@login_required
def addpatient(req):
    if req.method == 'POST':
        form = PatientForm(req.POST)
        if form.is_valid():
            form.save()
            return redirect('/listp')
    form = PatientForm()
    return render(req,"addpatient.html",context={"form":form})

@login_required
def listpatient(req):
    qs = Patient.objects.all()
    return render(req,"listpatient.html",context={"qs":qs})
    
@login_required
def editpatient(req,id):
    row = Patient.objects.get(id=id)
    if req.method == 'POST':
        form = PatientForm(req.POST,instance=row)
        if form.is_valid():
            form.save()
            return redirect('/listp')
    form = PatientForm(instance=row)
    return render(req,"editpatient.html",context={"form":form})


@login_required
def deletepatient(req,id):
    row = Patient.objects.get(id=id)
    if req.method == 'POST':
        row.delete()
        return redirect('/listp')
    else:
        return render(req,"deletepatient.html",context={"row":row})


# doctor
@login_required
def adddoctor(req):
    if req.method == 'POST':
        form = DoctonForm(req.POST)
        if form.is_valid():
            form.save()
            return redirect('/listd')
    form = DoctonForm()
    return render(req,"adddoctor.html",context={"form":form})

@login_required
def listdoctor(req):
    qs = Doctor.objects.all()
    return render(req,"listdoctor.html",context={"qs":qs})


@login_required
def editdoctor(req,id):
    row = Doctor.objects.get(id=id)
    if req.method == 'POST':
        form = DoctonForm(req.POST,instance=row)
        if form.is_valid():
            form.save()
            return redirect('/listd')
    form = DoctonForm(instance=row)
    return render(req,"editdoctor.html",context={"form":form})


@login_required
def deletedoctor(req,id):
    row = Doctor.objects.get(id=id)
    if req.method == 'POST':
        row.delete()
        return redirect('/listd')
    return render(req,"deletedoctor.html",context={"row":row})


@login_required
def addaptm(req):
    if req.method == 'POST':
        d = Doctor.objects.get(name=req.POST.get("doctor"))
        p = Patient.objects.get(name=req.POST.get("patient"))
        date = req.POST.get("date")
        time = req.POST.get("time")
        desc = req.POST.get("desc")
        Appointment.objects.create(doctor=d,patient=p,date=date,time=time,description=desc)
        return redirect ('/lista')
    qsd = Doctor.objects.all()
    qsp = Patient.objects.all()
    return render(req,"appointment.html",context={"qsd":qsd,"qsp":qsp}) 


@login_required
def lista(req):
    qs = Appointment.objects.all()
    return render(req,"lista.html",context={"qs":qs})



# Authenticetion an aurthorication

def registration_view(req):
    if req.method == 'POST':
        form = RegistrationForm(req.POST)
        if form.is_valid():
            form.save()
            return redirect('/login')
    form = RegistrationForm()
    return render(req,"registration.html",context={"form":form})
    
def login_view(req):
    if req.method == 'POST':
        username = req.POST['username']
        password = req.POST['password']
        user = authenticate(req,username=username,password=password)
        if user:
            login(req,user)
            return redirect('/home')
        else:
            return render(req,"login.html")
    return render(req,"login.html")

@login_required
def logout_view(req):
    logout(req)
    return redirect('/login')

