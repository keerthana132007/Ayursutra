from django.urls import path

from . import views

urlpatterns = [
    path('', views.home,
         name='home'),
         path('register/', views.patient_registration, name='patient_registration'),
         path('patients/', views.patient_list, name='patient_list'),
         path('edit/<int:patient_id>/', views.patient_edit, name='patient_edit'),
         path('delete/<int:patient_id>/', views.patient_delete, name='patient_delete'),
         path('therapy-register/', views.therapy_registration, name='therapy_registration'),
         path('therapies/', views.therapy_list, name='therapy_list'),
         path('therapy-edit/<int:therapy_id>/', views.therapy_edit, name='therapy_edit'),
         path('therapy-delete/<int:therapy_id>/', views.therapy_delete, name='therapy_delete'),
         path('patient-therapies/', views.patient_therapy_list, name='patient_therapy_list'),
         path('assign-therapy/', views.assign_therapy, name='assign_therapy'),
         path('dashboard/', views.dashboard, name='dashboard'),

]