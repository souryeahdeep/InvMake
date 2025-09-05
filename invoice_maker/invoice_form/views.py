from django.shortcuts import render,redirect
from invoice_form.models import BuyerModel,ProductModel

def home(request):
    buyerset=BuyerModel.objects.all()
    
    productset=ProductModel.objects.all()
    context={'buyer':buyerset,'products':productset}
    return render(request,"home.html",context=context)

def buyer(request):
    if request.method=='POST':
        data=request.POST
        invoice_date=data.get('invoice_date')
        invoice_no=data.get('invoice_no')
        buyer_name=data.get('buyer_name')
        buyer_gstin=data.get('buyer_gstin')
        seller_name=data.get('seller_name')
        seller_gstin=data.get('seller_gstin')
        uan=data.get('uan')
        BuyerModel.objects.create(
            invoice_date=invoice_date,
            invoice_no=invoice_no,
            buyer_name=buyer_name,
            buyer_gstin=buyer_gstin,
            seller_name=seller_name,
            seller_gstin=seller_gstin,
            uan=uan
        )  
        return redirect("home")
    return render(request, "buyers.html")

def products(request):
    if request.method=='POST':
        data=request.POST
        product_description=data.get('product_description')
        product_quantity=data.get('product_quantity')
        product_price=data.get('product_price')
        sac=data.get('sac')
        ProductModel.objects.create(
            product_description=product_description,
            product_quantity=product_quantity,
            product_price=product_price,
            sac=sac,
            amount=int(product_quantity)*float(product_price)
        )
        return redirect('home')
    return render(request, "products.html")

def generate(request):
    buyerset=BuyerModel.objects.all()
    productset=ProductModel.objects.all()   
    context={'buyer':buyerset,'products':productset}
    return render(request,'final_form.html',context=context)

