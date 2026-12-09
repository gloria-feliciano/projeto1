#Ele é responsável por registrar os modelos da aplicação no painel administrativo do Django.

#mporta o módulo admin do Django. Esse módulo disponibiliza as ferramentas necessárias para configurar e administrar o painel administrativo.
from django.contrib import admin

from .models import Categoria

#registra o modelo Categoria no painel adm do django
admin.site.register(Categoria)
