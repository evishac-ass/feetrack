from django.shortcuts import render,redirect,get_object_or_404
from .models import Student, Fee , FeePayment, FeeType
from django.db.models import Sum
from django.contrib.auth import logout
from decimal import Decimal



def student_login(request):

    if request.method == "POST":

        student_id = request.POST.get("student_id")
        phone = request.POST.get("phone")

        try:
            student = Student.objects.get(student_id=student_id, phone=phone)

            request.session['student_id'] = student.id
            request.session['student_name'] = student.name

            return redirect('/student-dashboard/')

        except Student.DoesNotExist:
            return render(request,'fees/student_login.html',{'error':'Invalid Student ID or Phone'})

    return render(request,'fees/student_login.html')

def student_dashboard(request):

    if 'student_id' not in request.session:
        return redirect('/student-login/')

    name = request.session['student_name']

    return render(request,'fees/student_dashboard.html',{'name':name})

def login(request):

    if request.method == "POST":

        username = request.POST['username']
        password = request.POST['password']

        if username == "admin" and password == "1234":
            request.session['admin'] = True
            return redirect('dashboard')

    return render(request,'fees/login.html')

def home(request):

    return render(request,'fees/home.html')



def student_fee_status(request):

    students = Student.objects.all()
    data = []

    total_fee_per_student = Decimal('8500')

    for s in students:

        paid = FeePayment.objects.filter(student=s).aggregate(Sum('amount'))['amount__sum'] or Decimal('0')

        pending = total_fee_per_student - paid

        data.append({
            'name': s.name,
            'paid': paid,
            'pending': pending
        })

    return render(request, 'fees/student_fee_status.html', {'students': data})



def dashboard(request):

    students = Student.objects.all()
    fee_types = FeeType.objects.all()

    # total fee per student
    total_fee_per_student = sum(Decimal(ft.amount) for ft in fee_types)

    student_list = []
    total_paid = Decimal('0')
    total_pending = Decimal('0')

    for student in students:

        paid = FeePayment.objects.filter(student=student).aggregate(total=Sum('amount'))['total'] or Decimal('0')

        pending = total_fee_per_student - paid

        total_paid += paid
        total_pending += pending

        student_list.append({
            'student': student,
            'paid': paid,
            'pending': pending
        })

    context = {
        'total_students': students.count(),
        'total_fees': total_fee_per_student * students.count(),
        'total_paid': total_paid,
        'total_pending': total_pending,
        'student_list': student_list
    }

    return render(request,'fees/dashboard.html',context)




def student_fee_status(request):

    students = Student.objects.all()

    total_fee_per_student = Decimal('8500')

    data = []

    for s in students:

        paid = FeePayment.objects.filter(student=s).aggregate(Sum('amount'))['amount__sum'] or Decimal('0')

        pending = total_fee_per_student - paid

        data.append({
            'name': s.name,
            'paid': paid,
            'pending': pending
        })

    return render(request,'fees/student_fee_status.html',{'students':data})          

   
def students(request):

    data = Student.objects.all()
    return render(request,'fees/students.html',{'data':data})

def add_student(request, cls=None):
    if request.method == "POST":
        sid = request.POST['sid']
        name = request.POST['name']
        student_class = cls if cls else request.POST['class']
        section = request.POST.get('section', '')
        gender = request.POST.get('gender', '')
        dob = request.POST.get('dob', '')
        phone = request.POST.get('phone', '')
        parent_name = request.POST.get('parent_name', '')
        parent_phone = request.POST.get('parent_phone', '')
        address = request.POST.get('address', '')
        admission_no = request.POST.get('admission_no', '')
        admission_date = request.POST.get('admission_date', '')

        # ✅ Create Student instance without saving yet
        student = Student(
            student_id=sid,
            name=name,
            student_class=student_class,
            section=section,
            gender=gender,
            dob=dob,
            phone=phone,
            parent_name=parent_name,
            parent_phone=parent_phone,
            address=address,
            admission_no=admission_no,
            admission_date=admission_date
        )

        # ✅ Add photo if uploaded
        if 'photo' in request.FILES:
            student.photo = request.FILES['photo']

        # ✅ Save student to DB
        student.save()

        return redirect('students')

    return render(request, 'fees/add_student.html', {'cls': cls})

 
def class_students(request, cls):
    data = Student.objects.filter(student_class=cls)
    return render(request, 'fees/students.html', {'data': data, 'cls': cls})

# Fee Payment for a specific student
def payment(request, student_id):
    # Get the student
    student = get_object_or_404(Student, id=student_id)
    
    # Get or create a fee record for the student
    fee, created = Fee.objects.get_or_create(student=student, defaults={'total_fee': 0})
    
    if request.method == "POST":
        # Add the paid amount
        paid_amount = float(request.POST['paid_fee'])
        fee.paid_fee += paid_amount
        fee.save()
        return redirect('students')  # redirect to student list after payment
    
    return render(request, 'fees/payment.html', {'student': student, 'fee': fee})

def edit_student(request,id):

    student = get_object_or_404(Student,id=id)

    if request.method == "POST":

        student.name = request.POST.get('name')
        student.phone = request.POST.get('phone')
        student.parent_name = request.POST.get('parent_name')
        student.parent_phone = request.POST.get('parent_phone')
        student.address = request.POST.get('address')
        if 'photo' in request.FILES:
            student.photo = request.FILES['photo']
        student.save()

        return redirect('students')

    return render(request,'fees/edit_student.html',{'student':student})


def delete_student(request,id):

    student = get_object_or_404(Student,id=id)
    student.delete()

    return redirect('students')


def pay_fee(request,id):

    student = Student.objects.get(id=id)
    fee_types = FeeType.objects.all()

    if request.method == "POST":

        fee_type = request.POST['fee_type']
        amount = request.POST['amount']
        date = request.POST['date']

        FeePayment.objects.create(
            student=student,
            fee_type_id=fee_type,
            amount=amount,
            payment_date=date
        )

        return redirect('payment_records')

    return render(request,'fees/pay_fee.html',{
        'student':student,
        'fee_types':fee_types
    })
    
def payment_records(request):

    payments = FeePayment.objects.all()

    return render(request,'fees/payment_records.html',{
        'payments':payments
    })
    

def logout_view(request):

    logout(request)

    return render(request,'fees/logout.html')

def fee_types(request):
    fees = FeeType.objects.all()
    return render(request,'fees/fee_types.html',{'fees':fees})




def reports(request):

    students = Student.objects.all()

    student_fees = []

    for s in students:
        total = FeePayment.objects.filter(student=s).aggregate(Sum('amount'))['amount__sum'] or 0

        student_fees.append({
            'name': s.name,
            'total': total
        })

    total_fees = FeePayment.objects.aggregate(Sum('amount'))['amount__sum'] or 0

    context = {
        'student_fees': student_fees,
        'total_fees': total_fees
    }

    return render(request, 'fees/reports.html', context)

def add_fee_type(request):

    if request.method == "POST":
        name = request.POST['name']
        amount = request.POST['amount']

        FeeType.objects.create(
            name=name,
            amount=amount
        )

        return redirect('fee_types')

    return render(request,'fees/add_fee_type.html')

def add_payment(request):

    students = Student.objects.all()
    feetypes = FeeType.objects.all()

    if request.method == "POST":

        student_id = request.POST['student']
        fee_type_id = request.POST['fee_type']
        amount = request.POST['amount']
        payment_date = request.POST.get('payment_date')

        student = Student.objects.get(id=student_id)
        fee_type = FeeType.objects.get(id=fee_type_id)

        FeePayment.objects.create(
            student=student,
            fee_type=fee_type,
            amount=amount,
            payment_date=payment_date
        )
        fee, created = Fee.objects.get_or_create(student=student, defaults={'total_fee':0, 'paid_fee':0})
        fee.total_fee += float(fee_type.amount)  # add total fee
        fee.paid_fee += float(amount)            # add paid amount
        fee.save()
        return redirect('payment_records')
    return render(request,'fees/add_payment.html',{
        'students':students,
        'feetypes':feetypes
    })
    
def edit_fee_type(request, id):

    fee = get_object_or_404(FeeType, id=id)

    if request.method == "POST":
        fee.fee_name = request.POST['fee_name']
        fee.amount = request.POST['amount']
        fee.save()

        return redirect('fee_types')

    return render(request,'fees/edit_fee_type.html',{'fee':fee})

def delete_fee_type(request, id):

    fee = get_object_or_404(FeeType, id=id)
    fee.delete()

    return redirect('fee_types')



def pending_students(request):

    students = Student.objects.all()

    pending_list = []

    total_fee = Decimal('8500')

    for student in students:

        paid = FeePayment.objects.filter(student=student).aggregate(Sum('amount'))['amount__sum'] or Decimal('0')

        pending = total_fee - paid

        if pending > 0:

            pending_list.append({
                'student': student,
                'paid': paid,
                'pending': pending
            })

    return render(request,'fees/pending_students.html',{'pending_list':pending_list})

def print_slip(request, id):

    payment = get_object_or_404(FeePayment, id=id)

    return render(request, 'fees/print_slip.html', {
        'payment': payment
    })

def view_slip(request, id):

    payment = get_object_or_404(FeePayment, id=id)

    return render(request, 'fees/view_slip.html', {
        'payment': payment
    })

def school_profile(request):
    return render(request, 'fees/school_profile.html')

def student_detail(request, id):
    student = get_object_or_404(Student, id=id)
    return render(request, 'fees/student_detail.html', {'student': student})