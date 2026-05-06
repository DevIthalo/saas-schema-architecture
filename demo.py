import os
import django
import random
from decimal import Decimal

# 1. Initializing the Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'saas_silo_total.settings')
django.setup()

from clients.models import Client, Domain
from sales.models import Sales 
from django_tenants.utils import schema_context

def run_demo():
    print("Beginning the demonstration of the Total Silo Architecture...\n")

    # 2. Creating the Public Schema (Required)
    if not Client.objects.filter(schema_name='public').exists():
        print("Creating the Public Schema...")
        tenant_publico = Client(schema_name='public', name='SaaS Admin')
        tenant_publico.save()
        Domain.objects.create(domain='localhost', tenant=tenant_publico, is_primary=True)

    # 3. Creating the Tenants
    clientes_demo = [
        {
            'schema': 'loja_alpha', 
            'name': 'Loja Alpha', 
            'email': 'lojaalpha@gmail.com',
            'domain': 'alpha.localhost'
         },
        {
            'schema': 'loja_beta', 
            'name': 'Loja Beta', 
            'email': 'lojabeta@gmail.com',
            'domain': 'beta.localhost'
        }
    ]

    for dados in clientes_demo:
        if not Client.objects.filter(schema_name=dados['schema']).exists():
            print(f"Creating the Tenant and Schema for: {dados['name']}...")
            cliente = Client(schema_name=dados['schema'], name=dados['name'], email=dados['email'])
            cliente.save()
            Domain.objects.create(domain=dados['domain'], tenant=cliente, is_primary=True)

    # 4. Insert and test data using Context Switching
    print("\nPopulating Sales Data in Separate Silos...")
    produtos = ['Notebook', 'Smartphone', 'Monitor', 'Teclado Mecânico']

    # Simulating operations within the Loja Alpha schema
    with schema_context('loja_alpha'):
        # Delete old sales if the script is run more than once
        Sales.objects.all().delete() 
        
        # Creates 3 random sales
        for _ in range(3):
            Sales.objects.create(
                product_name=random.choice(produtos),
                quantity=random.randint(1, 5),
                total_amount=Decimal(random.uniform(100.0, 5000.0)).quantize(Decimal('0.00')),
                metadata={'origem': 'Instagram Ads', 'cliente_novo': True}
            )
        print(f"✅ Sales registered in schema 'loja_alpha': {Sales.objects.count()}")

    # Simulating operations within the Loja Beta schema
    with schema_context('loja_beta'):
        Sales.objects.all().delete()
        for _ in range(5): # Loja Beta tem 5 vendas
            Sales.objects.create(
                product_name=random.choice(produtos),
                quantity=random.randint(1, 2),
                total_amount=Decimal(random.uniform(50.0, 1500.0)).quantize(Decimal('0.00')),
                metadata={'origem': 'Email Marketing', 'cliente_novo': False}
            )
        print(f"✅ Sales registered in schema 'loja_beta': {Sales.objects.count()}")

    # 5. The Final Proof of Isolation
    print("\nTeste de Isolamento:")
    with schema_context('loja_alpha'):
        print(f"If I am logged into Loja Alpha, I see {Sales.objects.count()} sales.")
        
    with schema_context('loja_beta'):
        print(f"If I am logged into Loja Beta, I see {Sales.objects.count()} sales.")

    print("\nDemonstration completed successfully! Zero data leakage.")

if __name__ == '__main__':
    run_demo()