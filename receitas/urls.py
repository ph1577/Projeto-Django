from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),
    path('receita/<int:id>/', views.receita_detail, name='receita_detail'),
    path('nova/', views.nova_receita, name='nova_receita'),
    path('editar/<int:id>/', views.editar_receita, name='editar_receita'),
    path('deletar/<int:id>/', views.deletar_receita, name='deletar_receita'),
    path('registrar/', views.registrar, name='registrar'),
    path('login/', auth_views.LoginView.as_view(template_name='receitas/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
]
