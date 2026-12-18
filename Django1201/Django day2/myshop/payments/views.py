from django.shortcuts import render
from .models import Payment

# Create your views here.
def payment(request):
    # if request.method=="POST":
    #     customers_name=request.POST.get('customers_name')
    #     amount=request.POST.get('amount')
    #     payment=Payment(customers_name=customers_name,amount=amount)  #Object
    #     payment.save()
    # return render(request,'payments/payment.html')
    payments=Payment.objects.all() #we are getting existing data from Payment table and storing it in payments variable
    return render(request,'payments/payment.html',{'payments':payments})
