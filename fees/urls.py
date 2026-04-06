from django.contrib import admin
from django.urls import path
from . import views


urlpatterns = [

    path('home/', views.home, name='home'),
    path('login/', views.login, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('students/', views.students, name='students'),
    path('add-student/', views.add_student, name='add_student'),
    path('class/<int:cls>/', views.class_students, name='class_students'),
    path('payment/<int:student_id>/', views.payment, name='payment'),
    path('edit_student/<int:id>/', views.edit_student, name='edit_student'),
    path('delete_student/<int:id>/', views.delete_student, name='delete_student'),
    path('student/<int:id>/', views.student_detail, name='student_detail'),
    path('fee-types/', views.fee_types, name='fee_types'),
    path('student/<int:id>/', views.student_detail, name='student_detail'),
    
    path('add-fee-type/', views.add_fee_type, name='add_fee_type'),

    path('payment-records/', views.payment_records, name='payment_records'),
    
    path('add-payment/', views.add_payment, name='add_payment'),


    path('reports/', views.reports, name='reports'),

    path('logout/', views.logout_view, name='logout'),

    path('edit-fee-type/<int:id>/', views.edit_fee_type, name='edit_fee_type'),
    path('delete-fee-type/<int:id>/', views.delete_fee_type, name='delete_fee_type'),
    path('student-fee-status/', views.student_fee_status, name='student_fee_status'),
    path('pending-students/', views.pending_students, name='pending_students'),
    
    path('student-login/', views.student_login, name='student_login'),
    path('student-dashboard/', views.student_dashboard, name='student_dashboard'),
    path('print-slip/<int:id>/', views.print_slip, name='print_slip'),
    path('view-slip/<int:id>/', views.view_slip, name='view_slip'),
    path('school-profile/', views.school_profile, name='school_profile'),
]


