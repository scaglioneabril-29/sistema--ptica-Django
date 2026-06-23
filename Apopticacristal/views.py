from django.shortcuts import render, redirect, get_object_or_404
from .models import Cliente
from .forms import ClienteForm



# LISTA

def index(request):

    clientes = Cliente.objects.all()

    return render(request, "clientes/index.html", {
        "clientes": clientes
    })



# DETALLE

def detalle_cliente(request, id):

    cliente = get_object_or_404(Cliente, id=id)

    return render(request, "clientes/detalle.html", {
        "cliente": cliente
    })



# ALTA
def crear_cliente(request):

    if request.method == "POST":

        formulario = ClienteForm(request.POST)

        if formulario.is_valid():

            formulario.save()

            return redirect("index")


    else:

        formulario = ClienteForm()


    return render(request,"clientes/formulario.html",{
        "formulario": formulario
    })



# MODIFICAR
def modificar_cliente(request,id):

    cliente = get_object_or_404(Cliente,id=id)


    if request.method=="POST":

        formulario = ClienteForm(request.POST, instance=cliente)


        if formulario.is_valid():

            formulario.save()

            return redirect("index")


    else:

        formulario = ClienteForm(instance=cliente)


    return render(request,"clientes/formulario.html",{
        "formulario":formulario
    })



# BAJA
def eliminar_cliente(request,id):

    cliente = get_object_or_404(Cliente,id=id)

    cliente.delete()

    return redirect("index")