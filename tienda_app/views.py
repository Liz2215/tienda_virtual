from django.shortcuts import render

# Create your views here.

def inicio(request):
    productos = [
        {"nombre": "Camisa" , "precio": 40_000},
        {"nombre": "Pantalón" , "precio": 60_000},
        {"nombre": "Zapatos" , "precio": 80000},
    ]
    
    for producto in productos:
        producto['clasificacion'] = clasificar_producto(producto['precio'])
        
    return render(request, 'productos/inicio.html', {
        "productos": productos
    })
def clasificar_producto(precio):
    if precio >=50_000:
        return"Caro"
    else:
        return"Barato"
