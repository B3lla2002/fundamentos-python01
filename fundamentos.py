# variables
name = "jhon" # string
last_name = "doakes" # string
age = 35 # integer
height = 1.80 # float
is_student = False # boolean

# operadores de comparacion
# mayor que >
# menor que <
# igual a ==
# diferente de !=
# mayor o igual que >=
# menor o igual que <=

# condicionales
# age = 10 # int
# if age >= 18:
#     print("Eres mayor de edad")
# else:
#     print("Eres menor de edad")

# condicionales encadenados
# week_day = "sabado"
# 
# if week_day == "lunes":# 
#     print("Es lunes")
#
# elif week_day == "martes":# 
#    print("Es martes")
#
# elif week_day == "miercoles":# 
#    print("Es miercoles")

# elif week_day == "jueves":
#     print("Es jueves")

# elif week_day == "viernes":# 
#     print("Es viernes")

# elif week_day == "sabado":# 
#     print("Es sabado")

# elif week_day == "domingo":# 
#    print("Es domingo")

# else: 
#    print("No es lunes, ni martes, ni miercoles, ni jueves, ni viernes, ni domingo")

# operadores logicos
# and
# or 
# not

# evaluar entrada a discoteca
# fines de semana (viernes y sabado) despues de las 21:00
week_day = input("ingrese el dia:") 

if (week_day == "sabado") or (week_day == "viernes"):
    age = int(input("Edad:"))
    hour = int(input("Hora:"))
    if (age >= 18) and (hour >= 21):
        print("Puedes entrar a la discoteca")
    else:
        print("No puedes entrar a la discoteca")
else:
    print("Hoy no es fin de semana")