from django.contrib import admin
from Apopticacristal.models import (Cliente,Proveedor,Producto,Receta,Venta,DetalleVenta)

admin.site.register(Cliente)
admin.site.register(Proveedor)
admin.site.register(Producto)
admin.site.register(Receta)
admin.site.register(Venta)
admin.site.register(DetalleVenta)