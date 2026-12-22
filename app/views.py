from django.shortcuts import render
from app.forms import *
from django.http import HttpResponse, HttpResponseRedirect
from django.core.mail import send_mail
from django.contrib.auth import authenticate, login,logout
from django.urls import reverse
from django.contrib.auth.decorators import login_required





def registration(request):
    EUMFO = UserMF()
    EPMFO = profileMF()

    d = {'EUMFO': EUMFO, 'EPMFO': EPMFO}

    if request.method == 'POST' and request.FILES:
        NMUMFDO = UserMF(request.POST)
        NMPMFDO = profileMF(request.POST, request.FILES)

        if NMUMFDO.is_valid() and NMPMFDO.is_valid():

            MUFDO = NMUMFDO.save(commit=False)
            pw = NMUMFDO.cleaned_data['password']
            MUFDO.set_password(pw)
            MUFDO.save()

            MPFDO = NMPMFDO.save(commit=False)
            MPFDO.username = MUFDO
            MPFDO.save()


            send_mail('Registration',
                                  'Ur registration is Successfull',
                                  'balu1435reddy@gmail.com',
                                  [MUFDO.email],
                                  fail_silently=False)

            return HttpResponse('registration is successful')

        else:
            return HttpResponse('invalid data')

        

    return render(request, 'registration.html', d)

def home(request):
    username=request.session.get('username')
    if username:
        d={'username':username}
        return render(request,'home.html',d)
    return render(request,'home.html')


def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        AUO = authenticate(username=username, password=password)

        if AUO:
            if AUO.is_active:
                login(request, AUO)
                request.session['username'] = username
                return HttpResponseRedirect(reverse('home'))
            else:
                return HttpResponse('Not an active user')
        else:
            return HttpResponse('Invalid credentials')

    return render(request, 'user_login.html')




@login_required
def user_logout(request):
    logout(request)
    return HttpResponseRedirect(reverse('home'))

@login_required
def profile_display(request):
    UO = request.user
    PO = profile.objects.get(username=UO)

    d = {'UO': UO, 'PO': PO}

    return render(request, 'profile_display.html', d)