from django.db import models

class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    dni = models.IntegerField(unique=True)
    edad = models.IntegerField()
    telefono = models.CharField(max_length=20, blank=True)
    email = models.EmailField()

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


class Proveedor(models.Model):
    nombre = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20)
    email = models.EmailField()

    def __str__(self):
        return self.nombre


class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()
    marca = models.CharField(max_length=100)
    proveedor = models.ForeignKey(
        Proveedor,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.nombre


class Receta(models.Model):
    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.CASCADE
    )

    fecha = models.DateField()

    od_esfera = models.DecimalField(max_digits=4, decimal_places=2)
    oi_esfera = models.DecimalField(max_digits=4, decimal_places=2)

    od_cilindro = models.DecimalField(max_digits=4, decimal_places=2)
    oi_cilindro = models.DecimalField(max_digits=4, decimal_places=2)

    observaciones = models.TextField()

    def __str__(self):
        return f"Receta {self.id}"


class Venta(models.Model):
    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.CASCADE
    )
    fecha = models.DateField()
    total = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"Venta {self.id}"


class DetalleVenta(models.Model):
    venta = models.ForeignKey(
        Venta,
        on_delete=models.CASCADE
    )
    producto = models.ForeignKey(
        Producto,
        on_delete=models.CASCADE
    )
    cantidad = models.IntegerField()
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"Detalle {self.id}"