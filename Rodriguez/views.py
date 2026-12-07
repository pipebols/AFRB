from django.shortcuts import render

def Inicio(request):
    return render (request, "Barrientos/inicio.html")
def Registro(request):
    if request.method == "POST":
        nombre = request.POST.get('nombre')
        apellidop = request.POST.get('apellidop')
        apellidom = request.POST.get('apellidom')
        edad = request.POST.get('edad')
        genero = request.POST.get('genero')
        intereses = request.POST.getlist('intereses')

        print('Tus datos registrados son:')
        print('Nombre:', nombre)
        print('Apellido paterno:', apellidop)
        print('Apellido materno:', apellidom)
        print('Edad:', edad)
        print('Genero:', genero)
        print('Intereses:', intereses)
        return render (request, "Barrientos/formregistro.html")
def Form2(request):
    return render (request, "Barrientos/formulario2.html")
def Form3(request):
    return render (request, "Barrientos/formulario3.html")