from django.contrib import admin
from django.urls import path
from Sistema_Alunos import views
from Sistema_Alunos.views import login_view, logout_view
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.dashboard, name='home'),
    path('index/', views.index, name='index'),
    # Changed 'cadastro' to 'cadastro_alunos'
    path('cadastro/', views.cadastrar_aluno, name='cadastro'),
    path('buscar_aluno/', views.buscar_aluno, name='buscar_aluno'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('detalhes_aluno/<str:id_aluno>/', views.detalhes_aluno, name='detalhes_aluno'),
    path('aluno/editar/<str:id_aluno>/', views.editar_aluno, name='editar_aluno'),
    path('aluno/excluir/<str:id_aluno>/', views.excluir_aluno, name='excluir_aluno'),
    path('editar_notas/<str:id_aluno>/', views.editar_notas, name='editar_notas'),
    path('dashboard/', views.dashboard, name='dashboard'),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
