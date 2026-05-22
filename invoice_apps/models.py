from django.db import models

class Invoice(models.Model):
    customer_name = models.CharField(max_length=200)
    email = models.EmailField()
    gst_number = models.CharField(max_length=50, blank=True, null=True)
    invoice_number = models.CharField(max_length=50)
    date = models.DateField(auto_now_add=True)

    def subtotal(self):
        return sum(item.total() for item in self.items.all())

    def gst_amount(self):
        return self.subtotal() * 0.18  # 18% GST

    def grand_total(self):
        return self.subtotal() + self.gst_amount()


class InvoiceItem(models.Model):
    invoice = models.ForeignKey(Invoice, related_name='items', on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    quantity = models.IntegerField()
    price = models.FloatField()

    def total(self):
        return self.quantity * self.price
