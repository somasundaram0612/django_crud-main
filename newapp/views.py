from django.shortcuts import render, redirect
from .models import Member


def index(request):
    mem = Member.objects.all()
    return render(request, 'index.html', {'mem': mem})


def add(request):
    return render(request, 'add.html')


def addrec(request):
    mem = Member(
        firstname=request.POST.get('firstname'),
        lastname=request.POST.get('lastname'),
        username=request.POST.get('username'),
        dob=request.POST.get('dob'),
        email=request.POST.get('email'),
        std_code=request.POST.get('std_code'),
        contact=request.POST.get('contact'),
        address=request.POST.get('address'),
        district=request.POST.get('district'),
        state=request.POST.get('state'),
        pincode=request.POST.get('pincode'),
        country=request.POST.get('country')
    )
    mem.save()
    return redirect("/")


def delete(request, id):
    mem = Member.objects.get(id=id)
    mem.delete()
    return redirect("/")


def update(request, id):
    mem = Member.objects.get(id=id)
    return render(request, 'update.html', {'mem': mem})


def uprec(request, id):
    mem = Member.objects.get(id=id)

    mem.firstname = request.POST.get('firstname')
    mem.lastname = request.POST.get('lastname')
    mem.username = request.POST.get('username')
    mem.dob = request.POST.get('dob')
    mem.email = request.POST.get('email')
    mem.std_code = request.POST.get('std_code')
    mem.contact = request.POST.get('contact')
    mem.address = request.POST.get('address')
    mem.district = request.POST.get('district')
    mem.state = request.POST.get('state')
    mem.pincode = request.POST.get('pincode')
    mem.country = request.POST.get('country')

    mem.save()
    return redirect("/")