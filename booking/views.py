from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Appointment


def home(request):

    if request.method == 'POST':
        customer_name = request.POST.get('customer_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        service = request.POST.get('service')
        appointment_date = request.POST.get('appointment_date')
        appointment_time = request.POST.get('appointment_time')

        Appointment.objects.create(
            customer_name=customer_name,
            email=email,
            phone=phone,
            service=service,
            appointment_date=appointment_date,
            appointment_time=appointment_time
        )

        messages.success(
            request,
            'Appointment booked successfully!'
        )

        return redirect('/')

    return render(request, 'index.html')