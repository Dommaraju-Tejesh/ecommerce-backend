from django.db import models
from django.contrib.auth.models import User
from products.models import Product


class Order(models.Model):
    user = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True
    )
    payment_method = models.CharField(max_length=200, blank=True)
    tax_price = models.DecimalField(
        max_digits=7, decimal_places=2, default=0
    )
    shipping_price = models.DecimalField(
        max_digits=7, decimal_places=2, default=0
    )
    total_price = models.DecimalField(
        max_digits=7, decimal_places=2, default=0
    )
    is_paid = models.BooleanField(default=False)
    paid_at = models.DateTimeField(null=True, blank=True)
    is_delivered = models.BooleanField(default=False)
    delivered_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.created_at)


class OrderItem(models.Model):
    product = models.ForeignKey(
        Product, on_delete=models.SET_NULL, null=True
    )
    order = models.ForeignKey(
        Order, on_delete=models.CASCADE, related_name='order_items'
    )
    name = models.CharField(max_length=200)
    qty = models.IntegerField(default=0)
    price = models.DecimalField(
        max_digits=7, decimal_places=2, default=0
    )
    image = models.CharField(max_length=200)

    def __str__(self):
        return self.name


class ShippingAddress(models.Model):
    order = models.OneToOneField(
        Order, on_delete=models.CASCADE, related_name='shipping_address'
    )
    address = models.CharField(max_length=200)
    city = models.CharField(max_length=200)
    postal_code = models.CharField(max_length=20)
    country = models.CharField(max_length=200)

    def __str__(self):
        return self.address
