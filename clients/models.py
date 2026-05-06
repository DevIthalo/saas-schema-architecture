from django.db import models
from django_tenants.models import TenantMixin, DomainMixin


class Client(TenantMixin):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)
    
    auto_create_schema = True
    auto_drop_schema = True
    
    def __str__ (self):
        return f'{self.name} - {self.email}'
    
    class Meta():
        ordering = ['name']
        verbose_name = 'Client'
        verbose_name_plural = 'Clients'
    
class Domain(DomainMixin):
    pass