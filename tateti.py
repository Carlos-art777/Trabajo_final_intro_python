

tablero = ["0","1","2","3","4","5","6","7","8"]
contador=0
cruz="X"
circulo="O"
# creacion de tablero
def impresion_tablero():
        print(f" {tablero[0]} | {tablero[1]} | {tablero[2]} ")
        print("---|---|---")
        print(f" {tablero[3]} | {tablero[4]} | {tablero[5]} ")
        print("---|---|---")
        print(f" {tablero[6]} | {tablero[7]} | {tablero[8]} \n")
        
            
ganador=True
while ganador:

#comprobacion de ganador o empate    
    def verificar_ganador():
        combinaciones_ganadoras = [
            [0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]
            ]
        for a,b,c in combinaciones_ganadoras:
            if tablero[a] == tablero[b] == tablero[c] == cruz:
                print("\n****Ganador jugador 1****\n")
                return False

            elif tablero[a]==tablero[b]==tablero[c] == circulo:
                print("\n****Ganador jugador 2****\n")
                return False
            
            elif contador == 9:
                 print("Es un empate")
                 return False
        
        return True
    
    impresion_tablero()

#Verificar entrada de numeros
    def ingreso_numero(jugador):
        while True:
            n = input(f"turno {jugador}: ")

            if n.isdigit():
                n = int(n)
                if n <=8:
                    return n
                else :
                    print("ingrese un numero entre 0 y 8")
            else:
                print("ingrese un numero entre 0 y 8")
    
#establecer turnos y metodo de control de casillas ocupadas                   
    if contador % 2 == 0:    
        while True:
                jugador= ingreso_numero("jugador 1 (X)")
                if tablero[jugador] == circulo:
                    print("Casilla ocupada, intente otra.")
                elif  tablero[jugador] == cruz:
                     print("Casilla ocupada, intente otra.")        
                else:    
                    tablero[jugador]= cruz       
                    contador+=1
                    break

    else:
        while True:
                jugador= ingreso_numero("jugador 2 (O)")
                if tablero[jugador] == cruz:
                    print("Casilla ocupada, intente otra.")
                elif  tablero[jugador] == circulo:
                     print("Casilla ocupada, intente otra.")     
                else:    
                    tablero[jugador]= circulo      
                    contador+=1
                    break

    ganador=verificar_ganador()
impresion_tablero()    
    
