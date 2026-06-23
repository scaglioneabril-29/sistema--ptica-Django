from django.urls import path
from .views import *


urlpatterns = [

    path('', index, name="index"),

    path('cliente/<int:id>/', detalle_cliente, name="detalle"),

    path('crear/', crear_cliente, name="crear"),

    path('modificar/<int:id>/', modificar_cliente, name="modificar"),

    path('eliminar/<int:id>/', eliminar_cliente, name="eliminar"),

]