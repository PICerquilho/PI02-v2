import os
import django
import random
from faker import Faker
from django.core.files import File
from django.conf import settings
from django.core.files.base import ContentFile

# Ajuste esta variável com o nome do seu projeto principal
PROJECT_NAME = 'Sistema_PI'

# Configurar o ambiente Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', f'{PROJECT_NAME}.settings')
django.setup()

from Sistema_Alunos.models import Aluno, Nota

# Inicializar o gerador de dados falsos em português
fake = Faker('pt_BR')

def create_dummy_data(num_alunos=50):
    """
    Cria uma quantidade aleatória de alunos e suas notas.
    """
    series = [f"{i}ª Ano" for i in range(1, 10)]
    turmas = ['A', 'B', 'C']
    periodos = ['Manhã', 'Tarde']
    
    # Caminho para a foto padrão 'default.png'
    foto_path = os.path.join(settings.BASE_DIR, 'Sistema_Alunos', 'static', 'imagens', 'default.png')
    
    print(f'Criando {num_alunos} alunos aleatórios...')
    
    try:
        # Lê o conteúdo da imagem uma única vez
        with open(foto_path, 'rb') as f:
            foto_content = f.read()

        for i in range(num_alunos):
            # Gerar dados aleatórios para um aluno
            nome_completo = fake.name()
            id_aluno_ra = fake.unique.numerify(text='###########')
            rg = fake.unique.numerify(text='##########')
            cpf = fake.unique.numerify(text='###########')
            
            # Cria um ContentFile limpo a partir do conteúdo da imagem
            foto_file = ContentFile(foto_content, name='default.png')
            
            aluno = Aluno.objects.create(
                id_aluno=id_aluno_ra,
                nome=nome_completo,
                rg=rg,
                cpf=cpf,
                data_nascimento=fake.date_of_birth(minimum_age=6, maximum_age=17),
                contato=fake.numerify(text='(##) ####-####'),
                contato_emergencial=fake.numerify(text='(##) ####-####'),
                responsavel=fake.name(),
                serie=random.choice(series),
                turma=random.choice(turmas),
                periodo=random.choice(periodos),
                foto=foto_file,
            )
            
            # Lógica para gerar notas com a nova distribuição
            chance_categoria = random.randint(1, 100)

            if chance_categoria <= 50:
                # 50% de chance de ter notas altas (entre 8.0 e 10.0)
                bimestre1 = random.uniform(8.0, 10.0)
                bimestre2 = random.uniform(8.0, 10.0)
                bimestre3 = random.uniform(8.0, 10.0)
                bimestre4 = random.uniform(8.0, 10.0)
            elif chance_categoria <= 85: # 50% + 35% = 85%
                # 35% de chance de ter notas boas (entre 5.0 e 8.0)
                bimestre1 = random.uniform(5.0, 8.0)
                bimestre2 = random.uniform(5.0, 8.0)
                bimestre3 = random.uniform(5.0, 8.0)
                bimestre4 = random.uniform(5.0, 8.0)
            else:
                # 15% de chance de ter notas baixas (entre 0.0 e 5.0)
                bimestre1 = random.uniform(0.0, 5.0)
                bimestre2 = random.uniform(0.0, 5.0)
                bimestre3 = random.uniform(0.0, 5.0)
                bimestre4 = random.uniform(0.0, 5.0)

            Nota.objects.create(
                aluno=aluno,
                bimestre1=round(bimestre1, 2),
                bimestre2=round(bimestre2, 2),
                bimestre3=round(bimestre3, 2),
                bimestre4=round(bimestre4, 2),
            )
        
        print('Dados de alunos e notas criados com sucesso! 🎉')
        
    except FileNotFoundError:
        print(f"Erro: O arquivo '{foto_path}' não foi encontrado.")
        print("Certifique-se de que o arquivo 'default.png' está na pasta 'Sistema_Alunos/static/imagens/'.")

if __name__ == '__main__':
    create_dummy_data(num_alunos=223)
