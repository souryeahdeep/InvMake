from django.db import models

class BuyerModel(models.Model):
    invoice_date=models.DateField()
    invoice_no=models.IntegerField()
    buyer_name=models.CharField(max_length=100)
    buyer_gstin=models.CharField(max_length=100)
    seller_name=models.CharField(max_length=100)
    seller_gstin=models.CharField(max_length=100)
    uan=models.CharField(max_length=100)

class ProductModel(models.Model):
    product_description=models.TextField()
    product_quantity=models.IntegerField()
    product_price=models.FloatField()
    sac=models.IntegerField()
    amount=models.FloatField(default=0.0)

    


