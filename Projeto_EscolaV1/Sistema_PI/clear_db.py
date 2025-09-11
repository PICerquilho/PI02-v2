import os
import django
from django.conf import settings
from django.db import connection

# Ajuste esta variável com o nome do seu projeto principal
PROJECT_NAME = 'Sistema_PI'

# Configurar o ambiente Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', f'{PROJECT_NAME}.settings')
django.setup()

from Sistema_Alunos.models import Aluno, Nota

def clear_database():
    """
    Deleta todos os registros dos modelos Aluno e Nota.
    """
    print("Iniciando a limpeza do banco de dados...")
    
    # Deletar todos os registros de Nota
    total_notas = Nota.objects.count()
    if total_notas > 0:
        Nota.objects.all().delete()
        print(f"✅ {total_notas} registros de Notas deletados.")
    else:
        print("🔍 Nenhuma Nota para deletar.")

    # Deletar todos os registros de Aluno
    total_alunos = Aluno.objects.count()
    if total_alunos > 0:
        Aluno.objects.all().delete()
        print(f"✅ {total_alunos} registros de Alunos deletados.")
    else:
        print("🔍 Nenhum Aluno para deletar.")

    print("\nLimpeza concluída! Banco de dados está pronto para ser populado.")

if __name__ == '__main__':
    clear_database()