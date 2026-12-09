
#!/usr/bin/env python
# Indica que o arquivo deve ser executado utilizando o Python.

"""Utilitário de linha de comando do Django para tarefas administrativas."""

import os  # Permite interagir com o sistema operacional.
import sys  # Permite acessar argumentos e informações do Python.


def main():
    """Executa as tarefas administrativas."""

    # Informa ao Django onde estão as configurações do projeto.
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

    try:
        # Importa a função que interpreta e executa comandos do Django.
        from django.core.management import execute_from_command_line

    except ImportError as exc:
        # Caso o Django não possa ser importado, apresenta uma mensagem de erro.
        raise ImportError(
            "Não foi possível importar o Django. Verifique se ele está "
            "instalado e disponível no ambiente Python. Confira também "
            "se o ambiente virtual foi ativado."
        ) from exc

    # Executa o comando digitado no terminal.
    # sys.argv contém os argumentos recebidos pelo programa.
    execute_from_command_line(sys.argv)


# Verifica se este arquivo está sendo executado diretamente.
if __name__ == '__main__':
    # Se estiver, chama a função principal.
    main()
