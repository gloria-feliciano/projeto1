"""
arquivo responsável por preparar a aplicação para rodar em um servidor ASGI (Asynchronous Server Gateway Interface). Ele configura o ambiente Django e cria uma instância da aplicação ASGI que pode ser usada por servidores compatíveis com ASGI.

ASGI - padrão de comunicação entre aplicações Python e servidores web. Ele permite lidar com funcionalidades assíncronas, como conexões simultâneas e WebSockets.
"""

#importa módulos os do python - interagir com funcionalidades do sistema operacional
import os 

#prepara a aplicação django para funcionar com servidores compatíveis com ASGI
from django.core.asgi import get_asgi_application

"""
- os.environ: permite acessar e modificar variáveis de ambiente.
- setdefault(): define um valor somente se a variável ainda não existir.
- 'DJANGO_SETTINGS_MODULE': nome da variável.
- 'config.settings': indica onde estão as configurações principais do Django.
Em outras palavras, está dizendo ao Django:

"Utilize o arquivo settings.py que está dentro da pasta config."
"""
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

#carrega as configurações do Django e prepara a aplicação para receber requisições por meio de um servidor ASGI
application = get_asgi_application()
