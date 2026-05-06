from django.db import models

class Sales(models.Model):
    transaction_date = models.DateTimeField(auto_now_add=True)
    product_name = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField()
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    
    metadata = models.JSONField(
        blank=True,
        null=True,
        help_text='Stores unstructure data like lead source or customer profile'
    )
    
    def __str__(self):
       return  f'{self.product_name} - {self.quantity} - {self.total_amount}'

    class Meta():
        ordering = ['transaction_date']
        verbose_name = 'Sale'
        verbose_name_plural = 'Sales'
    
