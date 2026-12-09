#arquivo responsável por armazenar as configurações da aplicação dentro do projeto Django.

#Importa a classe AppConfig do Django. Essa classe fornece a estrutura necessária para configurar uma aplicação Django.
from django.apps import AppConfig

#Significa que FinanceiroConfig recebe funcionalidades e características da classe original AppConfig, podendo utilizá-las e personalizá-las.
class FinanceiroConfig(AppConfig):
    name = 'financeiro'
