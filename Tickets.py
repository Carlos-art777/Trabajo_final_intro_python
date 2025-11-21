import pickle, sys, os, random, json

os.system("cls") #para limpiar depende la terminal que usen en sus sistema puede variar clear se utiliza en linux y cls creo que en windows
ruta = "archivo.json"
os.path.isfile(ruta) # la palabra ruta obtendra el nombre del archivo y verificara que exista


print ("*** Hola, bienvenido al sistema de tickets ***\n")

while True:
 
 menu = ["1- Generar un nuevo ticket", "2- Leer un ticket", "3- Salir"] 
 for i in range (len(menu)):
   print(menu[i])

 #validacion de seleccion de menu  
 def ingresar_opcion ():
  while True:
   s = input("Seleccione: ")
   if s.isdigit():
     s = int(s)
     return s
   else:
     print ("ingrese una opcion valida")
   
 seleccion = ingresar_opcion()

 if seleccion == 1:  #generar diccionario con los datos del ticket
  z=True
  while z: 
   numero_random = random.randrange(1000, 9999) #con esto crean un numero random
   print("\nIngrese los datos para generar un nuevo ticket\n")
   ticket1= {}
   numero_ticket = "ticket"
   nombre = "nombre"
   ingrese_nombre = input("ingrese su nombre: ")
   sector= "sector"
   ingrese_sector = input("Ingrese su sector: ")
   asunto= "asunto"
   ingrese_asunto = input("ingrese su asunto: ")
   mensaje= "mensaje"
   ingrese_mensaje= input("ingrese un mensaje: ")
 
   ticket1[numero_ticket] = numero_random
   ticket1[nombre]= ingrese_nombre  
   ticket1[sector]= ingrese_sector
   ticket1[asunto]= ingrese_asunto
   ticket1[mensaje]= ingrese_mensaje

   with open("archivo.json", "r", encoding= "utf-8") as f:
     lista_ticket= json.load(f)

   lista_ticket.append(ticket1)  

   with open("archivo.json", "w", encoding= "utf-8") as f:
     json.dump(lista_ticket, f, indent=4)

   print(f"""
      ==========================================
            Se genero el siguiente Ticket
      ==========================================
      Su nombre: {ticket1["nombre"]}     Nº Ticket: {ticket1["ticket"]}
      Sector: {ticket1["sector"]}
      Asunto: {ticket1["asunto"]}

      Mensaje: {ticket1["mensaje"]}

       ----- Recordar su numero de ticket -----""")
   
   #menu de consulta para nuevo ticket
   def proximo_ticket():
     while True:
      nuevo_ticket = input("\n¿Desea generar un nuevo ticket? (s/n): ").lower().strip()
      if nuevo_ticket == "n":
        return False
      elif nuevo_ticket == "s":
        return True
      else:
       print("Ingrese una opcion valida")
  
   z= proximo_ticket()
    

 elif seleccion == 2:
  y=True
  while y: 
   with open ("archivo.json", "r", encoding="utf-8") as f:
     ticket = json.load(f)

   def buscar_ticket(): #validacion de numero ingresado
     while True:
      s = input("ingrese el numero del Ticket: ")
      if s.isdigit():
       s = int(s)
       return s
      else:
       print ("ingrese un numero por favor") 


#busqueda de ticket
   ticket_encontrado = "Ticket no encontrado" 
   ingresar_ticket= buscar_ticket()
   for t in ticket:
    if t["ticket"] == ingresar_ticket:
      ticket_encontrado = t
      break

   print(f"""
      ==========================================
            Se genero el siguiente Ticket
      ==========================================
      Su nombre: {ticket_encontrado["nombre"]}     Nº Ticket: {ticket_encontrado["ticket"]}
      Sector: {ticket_encontrado["sector"]}
      Asunto: {ticket_encontrado["asunto"]}

      Mensaje: {ticket_encontrado["mensaje"]}

       ----- Recordar su numero de ticket -----""")
   

#menu de consulta para nueva busqueda de ticket
   def proxima_busqueda():
     while True:
      nueva_busqueda = input("\n¿Desea buscar un nuevo ticket? (s/n): ").lower().strip()
      if nueva_busqueda == "n":
        return False
      elif nueva_busqueda == "s":
        return True
      else:
       print("Ingrese una opcion valida")
  
   y= proxima_busqueda()

  
 
#menu para salir del programa
 elif seleccion == 3:
   while True:
      confirmacion= input("¿Desea finalizar? (s/n): ").lower().strip()
      if confirmacion == "s":
        sys.exit()
      elif confirmacion == "n":
        break
      else:
         print ("ingrese una opcion valida")
 else:
   print("ingrese una opcion valida")
 



