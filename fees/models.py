from django.db import models
from django.db.models import Sum


class Student(models.Model):
    
    student_id = models.CharField(max_length=10)
    name = models.CharField(max_length=100)
    student_class = models.CharField(max_length=10)

    section = models.CharField(max_length=5)
    gender = models.CharField(max_length=10)
    dob = models.DateField(null=True, blank=True)

    phone = models.CharField(max_length=15)
    parent_name = models.CharField(max_length=100)
    parent_phone = models.CharField(max_length=15)
    address = models.TextField()

    admission_no = models.CharField(max_length=20)
    admission_date = models.DateField(null=True, blank=True)
    photo = models.ImageField(upload_to='student_photos/', null=True, blank=True)

    def __str__(self):
        return self.name


class Fee(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    total_fee = models.FloatField()
    paid_fee = models.FloatField(default=0)
    due_fee = models.FloatField(default=0)

    def save(self, *args, **kwargs):
        self.due_fee = self.total_fee - self.paid_fee
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.student.name} - ₹{self.due_fee}"
    
class FeeType(models.Model):

    name = models.CharField(max_length=100)
    amount = models.FloatField()

    def __str__(self):
        return self.name


class FeePayment(models.Model):

    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    fee_type = models.ForeignKey(FeeType, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10,decimal_places=2)
    payment_date = models.DateField()

    def __str__(self):
        return self.student.name
    
def delete_fee_type(request,id):

    fee = get_object_or_404(FeeType,id=id)
    fee.delete()

    return redirect('fee_types')

