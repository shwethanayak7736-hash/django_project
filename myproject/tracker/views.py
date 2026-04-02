from django.shortcuts import render,redirect
from .models import Transaction
def index(request):
    if request.method=="POST":
        text=request.POST['text']
        amount=float(request.POST['amount'])
        Transaction.objects.create(text=text,amount=amount)
        return redirect('/')
    transactions=Transaction.objects.all()

    income=sum(t.amount for t in transactions if t.amount>0)
    expense=sum(t.amount for t in transactions if t.amount<0)
    context={
        'transactions':transactions,
        'balance':income + expense,
        'income':income,
        'expense':expense
    }
    return render(request,'index.html',{'transactions':transactions})
def delete(request,id):
    Transaction.objects.get(id=id).delete()
    return redirect('/')


# Create your views here.
