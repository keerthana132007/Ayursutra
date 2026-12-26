from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Patient, Therapy, PatientTherapy
from django.db.models import Q
from django.shortcuts import get_object_or_404

def home(request):
    return HttpResponse("Welcome to Ayursutra - Panchakarma Patient Management System!")

def patient_registration(request):
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        age = request.POST.get('age')
        gender = request.POST.get('gender')
        phone_number = request.POST.get('phone_number')
        address = request.POST.get('address')
        medical_history = request.POST.get('medical_history')

        Patient.objects.create(
            full_name=full_name,
            age=age,
            gender=gender,
            phone_number=phone_number,
            address=address,
            medical_history=medical_history
        )

        return HttpResponse("Patient Registered Successfully!")

    return render(request, 'patient_form.html')
def therapy_registration(request):
    if request.method == 'POST':
        therapy_name = request.POST.get('therapy_name')
        description = request.POST.get('description')
        duration = request.POST.get('duration')
        cost = request.POST.get('cost')

        Therapy.objects.create(
            therapy_name=therapy_name,
            description=description,
            duration=duration,
            cost=cost
        )

        return HttpResponse("Therapy Registered Successfully!")

    return render(request, 'therapy_form.html')
def therapy_list(request):
    therapies = Therapy.objects.all()

    return render(request, 'therapy_list.html', {
        'therapies': therapies
    })
def therapy_edit(request, therapy_id):
    therapy = get_object_or_404(Therapy, therapy_id=therapy_id)

    if request.method == 'POST':
        therapy.therapy_name = request.POST.get('therapy_name')
        therapy.description = request.POST.get('description')
        therapy.duration = request.POST.get('duration')
        therapy.cost = request.POST.get('cost')

        therapy.save()

        return HttpResponse("Therapy Updated Successfully!")

    return render(request, 'therapy_edit.html', {'therapy': therapy})
def therapy_delete(request, therapy_id):
    therapy = get_object_or_404(Therapy, therapy_id=therapy_id)

    if request.method == 'POST':
        therapy.delete()
        return redirect('therapy_list')

    return render(request, 'therapy_delete.html', {'therapy': therapy})


def patient_list(request):
    search_query = request.GET.get('search', '')

    patients = Patient.objects.all()

    if search_query:
        patients = patients.filter(
            Q(full_name__icontains=search_query) |
            Q(phone_number__icontains=search_query)
        )
    patient_count = patients.count()
    return render(request, 'patient_list.html', {
    'patients': patients,
    'patient_count': patient_count
})
def patient_edit(request, patient_id):
    patient = get_object_or_404(Patient, patient_id=patient_id)

    if request.method == 'POST':
        patient.full_name = request.POST.get('full_name')
        patient.age = request.POST.get('age')
        patient.gender = request.POST.get('gender')
        patient.phone_number = request.POST.get('phone_number')
        patient.address = request.POST.get('address')
        patient.medical_history = request.POST.get('medical_history')

        patient.save()

        return HttpResponse("Patient Updated Successfully!")

    return render(request, 'patient_edit.html', {'patient': patient})
def patient_delete(request, patient_id):
    patient = get_object_or_404(Patient, patient_id=patient_id)

    if request.method == 'POST':
        patient.delete()
        return redirect('patient_list')

    return render(request, 'patient_delete.html', {'patient': patient})
def patient_therapy_list(request):
    assignments = PatientTherapy.objects.all()

    return render(request, 'patient_therapy_list.html', {
        'assignments': assignments
    })

def assign_therapy(request):
    patients = Patient.objects.all()
    therapies = Therapy.objects.all()

    if request.method == 'POST':
        patient_id = request.POST.get('patient')
        therapy_id = request.POST.get('therapy')
        assigned_date = request.POST.get('assigned_date')

        PatientTherapy.objects.create(
            patient_id=patient_id,
            therapy_id=therapy_id,
            assigned_date=assigned_date
        )

        return redirect('patient_therapy_list')

    return render(request, 'assign_therapy.html', {
        'patients': patients,
        'therapies': therapies
    })
def dashboard(request):
    total_patients = Patient.objects.count()
    total_therapies = Therapy.objects.count()
    total_assignments = PatientTherapy.objects.count()

    return render(request, 'dashboard.html', {
        'total_patients': total_patients,
        'total_therapies': total_therapies,
        'total_assignments': total_assignments,
    })
    

