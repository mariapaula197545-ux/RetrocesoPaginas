def Retroceder(HistorialPaginas, Pasos):
    
    #Caso 1: Si el historial de paginas esta vacio 
    if len(HistorialPaginas)== 0:
        return HistorialPaginas
    
    #Aca miramos la ultima pag visitada que es el tope de la pila 
    PaginaActual = HistorialPaginas[-1]
    
    #Caso 2: Si se encuentra un error 404, se detiene
    if "Error 404" in PaginaActual:
        print("Se encontro un Error 404, Retroceso detenido")
        return HistorialPaginas
    
    #Paso Recursivo: Se elimina la ultima pag del historial de paginas que es el tope de la pila 
    else:
        PaginaEliminada = HistorialPaginas.pop()
        print(f"Retrocediendo desde: {PaginaEliminada}")
        return Retroceder(HistorialPaginas, Pasos - 1)
    
#Prueba 
MiNavegacion = [
        "google.com", "uniminuto.edu.co", "Error 404: Campus Virtual", "github.com", "stackoverflow.com"
    ]
    
Resultado = Retroceder(MiNavegacion, 3)
print("Historial Final:", Resultado)
    
        