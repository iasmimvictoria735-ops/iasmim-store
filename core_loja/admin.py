from django.contrib import admin # [cite: 89]
from .models import Empresa, Produto, Cliente # [cite: 90] 

@admin.register(Empresa) # [cite: 91]
class EmpresaAdmin(admin.ModelAdmin): # [cite: 92]
    list_display = ('nome', 'ramo') # [cite: 93]

@admin.register(Produto) # [cite: 94]
class ProdutoAdmin(admin.ModelAdmin): # [cite: 95]
    list_display = ('nome', 'preco', 'empresa') # [cite: 96, 98]
    list_filter = ('empresa',) # [cite: 97, 99, 100]

@admin.register(Cliente) # [cite: 101]
class ClienteAdmin(admin.ModelAdmin): # Nota: O documento indica "class ProdutoAdmin" novamente com erro de digitação[cite: 102], mas o correto é ClienteAdmin.
    list_display = ('nome', 'cpf', 'email', 'telefone') # O documento diz para colocar "(os campos dos clientes)"[cite: 103].