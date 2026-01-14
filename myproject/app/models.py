from django.db import models

class Bike(models.Model):
    company = models.CharField(max_length=100)
    model_name = models.CharField(max_length=100)
    cost = models.IntegerField()
    photo = models.ImageField(upload_to='bikes/', null=True, blank=True)

    def __str__(self):
        return f"{self.company} - {self.model_name}"

class Sale(models.Model):
    PAYMENT_CHOICES = (
        ('Cash', 'Cash'),
        ('EMI', 'EMI'),
    )

    bike = models.ForeignKey(Bike, on_delete=models.CASCADE)
    payment_type = models.CharField(max_length=10, choices=PAYMENT_CHOICES)
    emi_months = models.IntegerField(null=True, blank=True)
    sale_date = models.DateTimeField(auto_now_add=True, null=True)

    def __str__(self):
        return f"{self.bike} - {self.payment_type}"
