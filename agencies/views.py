from django.shortcuts import render

def register_agency(request):
    return render(request, 'agencies/register.html')