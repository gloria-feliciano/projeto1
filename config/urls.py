"""
arquivo responsável por determinar o que acontece quando um usuário acessa uma URL específica do site.
    função de views: é responsável por processar a requisição do usuário e retornar uma resposta adequada.
1. importar views: from my_app import views
2. adicionar uma URL ao urlpatterns: path('', views.home, name='home')
    Visualizações baseadas em classes (Class-based views)
1. Adicione uma importação: from other_app.views import Home
2. Adicione uma URL ao urlpatterns: path('', Home.as_view(), name='home')
    Incluindo outra configuração de URLs (Including another URLconf)
1. Importe a função include(): from django.urls import include, path
2. Adicione uma URL ao urlpatterns: path('blog/', include('blog.urls'))


"""
#interface administrativa do django
from django.contrib import admin

#permite acriar rotas, associando um endereço a uma funcionalidade do sistema
from django.urls import path

#lista para armazenar as rotas do sistema, associando um endereço a uma funcionalidade do sistema
urlpatterns = [
    path('admin/', admin.site.urls),
]
