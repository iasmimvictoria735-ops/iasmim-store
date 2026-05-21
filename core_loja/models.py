from django.db import models # [cite: 42]

# 1. A Empresa [cite: 43]
class Empresa(models.Model): # [cite: 44]
    nome = models.CharField(max_length=100) # [cite: 45]
    ramo = models.CharField(max_length=50) # Ex: Farmácia, Petshop, Mercado [cite: 45, 46]

    def __str__(self): # [cite: 47]
        return self.nome # [cite: 48]

# 2. Produto [cite: 49]
class Produto(models.Model): # [cite: 50]
    empresa = models.ForeignKey(Empresa, on_delete=models.CASCADE) # [cite: 51, 52]
    nome = models.CharField(max_length=100) # [cite: 53]
    preco = models.DecimalField(max_digits=10, decimal_places=2) # [cite: 53, 54]

    def __str__(self): # [cite: 55]
        return f"{self.nome} ({self.empresa.nome})" # [cite: 56, 58]

# 3. Cliente [cite: 57]
class Cliente(models.Model): # Use sempre no singular por boa prática [cite: 59]
    # 1. Conexão SaaS (Obrigatório: de qual empresa é este cliente?) [cite: 60]
    empresa = models.ForeignKey(Empresa, on_delete=models.CASCADE) # [cite: 61, 62]

    # 2. Dados Pessoais [cite: 63]
    nome = models.CharField(max_length=150) # Texto curto com limite [cite: 64, 65]
    cpf = models.CharField(max_length=14, unique=True) # Unique impede CPF duplicado [cite: 66]
    email = models.EmailField() # Valida automaticamente se tem @ e .com [cite: 67, 68]
    telefone = models.CharField(max_length=20) # [cite: 70]
    data_nascimento = models.DateField() # Abre um calendário no Admin [cite: 71, 72]

    # 3. Endereço [cite: 73]
    endereco = models.CharField(max_length=255) # [cite: 74]
    cidade = models.CharField(max_length=100, default="Nova Porteirinha") # [cite: 75, 76]
    cep = models.CharField(max_length=9) # [cite: 77]

    # 4. Controle Interno [cite: 78]
    data_cadastro = models.DateTimeField(auto_now_add=True) # Grava a data/hora sozinho ao criar [cite: 79, 81]
    ativo = models.BooleanField(default=True) # Para "bloquear" clientes sem excluir os dados [cite: 82, 83]

    def __str__(self): # [cite: 84]
        return self.nome # [cite: 86]