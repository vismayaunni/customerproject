from django.shortcuts import render, redirect
from .forms import CustomerForm
from .models import Customer

def add_customer(request):
    if request.method == "POST":
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('all_customers')
    else:
        form = CustomerForm()

    return render(request, "add_customer.html", {"form": form})

def all_customers(request):
    customers = Customer.objects.order_by('name')  # sorted by name asc
    return render(request, "all_customers.html", {"customers": customers})

def filtered_customers(request):
    customers = Customer.objects.filter(email__endswith='@example.com')
    return render(request, "filtered_customers.html", {"customers": customers})
