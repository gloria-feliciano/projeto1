#arquivo responsável por armazenar os modelos de dados da aplicação dentro do projeto Django.

#Models - estrutura de um conjunto de dados que será armazenado no banco de dados.
from django.db import models
from datetime import date

#criando as categorias bases da aplicação (despesa e receita)

#transformar a classe em um modelo do django
class Categoria(models.Model):
    #identificar se a categoria pertence a receita ou despesa (opções permitidas para o campo)
    TIPO_CHOICES = [
        ('receita', 'Receita'), #receita - armazenado no banco de dados e Receita - texto apresentado ao usuário
        ('despesa', 'Despesa'),
    ]

    nome = models.CharField(max_length=100)

    tipo = models.CharField( #nome do campo que será armazenado (texto)
        max_length=10, #limite de caracteres
        choices=TIPO_CHOICES #conecta o campo às opções
    )

#definir função
    def __str__(self): #acessar o nome daquele objeto específico
        return self.nome #retorna o nome da categoria

    #armazena verdadeiro ou falso e toda categoria começa ativa
    ativo = models.BooleanField(
        default=True,
    )

#modelo de historico
class Transacao(models.Model):
    descricao = models.CharField(
        max_length=200,
        blank=True, #descrição pode ficar vazia
    )
    valor = models.DecimalField(
        max_digits=11,
        decimal_places=2,
    )
    #default - define valor padrão
    #date.today - retorna data atual
    data = models.DateField(
        default = date.today,
    )
    #conectar a transação com uma categoria (foreignKey)
    #PROTECT - para preservar o histórico
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.PROTECT, #impede que uma categoria seja excluída enquanto existirem transações vinculadas a ela
    )
    STATUS_CHOICES = [
        ('paga', 'Paga'),
        ('pendente', 'Pendente'),
    ]
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='pendente', #valor inicialsim
    )

    data_pagamento = models.DateField(
        null = True,
        blank = True,
    )

    def save(self, *args, **kwargs): #personaliza o método responsável por salvar a transação
        if self.status == 'paga' and self.data_pagamento is None:
            self.data_pagamento = date.today() #atribui a data atual ao objeto
        elif self.status == 'pendente':
            self.data_pagamento = None #se o status for pendente, limpa a data de pagamento
        super().save(*args, **kwargs) #executa o salvamento no banco de dados
