"""
preparar a aplicação para rodar em um servidor WSGI (Web Server Gateway Interface). Ele configura o ambiente Django e cria uma instância da aplicação WSGI que pode ser usada por servidores compatíveis com WSGI.
"""
#interagir com funcionalidades do sistema operacional
import os

#prepara a aplicação django para funcionar com servidores compatíveis com WSGI
from django.core.wsgi import get_wsgi_application

#define a variável de ambiente 'DJANGO_SETTINGS_MODULE' com o valor 'config.settings', que indica onde estão as configurações principais do Django.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

#carrega as configurações do Django e prepara a aplicação para receber requisições por meio de um servidor WSGI
application = get_wsgi_application()
