
from django.contrib import admin
from django.urls import path
from usuarios import views

urlpatterns=[
 path('admin/', admin.site.urls),
 path('login/', views.login_view, name='login'),
 path('logout/', views.logout_view, name='logout'),
 path('creditos/', views.creditos, name='creditos'),
 path('usuarios/', views.usuarios_listar, name='usuarios'),
 path('usuarios/crear/', views.usuarios_crear, name='usuarios_crear'),
 path('usuarios/eliminar/<int:id>/', views.usuarios_eliminar, name='usuarios_eliminar'),
 path('', views.login_view),
]
