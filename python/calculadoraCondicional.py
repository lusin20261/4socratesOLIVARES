print("============================")
print("       mi calculadora       ")
print("============================")

while True:

    print("")
    print("¿que operacion deseas realizar?")
    print("1. sumar")
    print("2. restar")
    print("3. salir")
    print("--------------------------------")

    opcion=input("elige una opcion")

    if opcion == "1"

        num1 = input("ingresa el primner numero")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero")
        num2 = int(num2)
        print("el resultado de la suma es:",num1+num2)

    elif opcion == "2"

        num1 = input("ingresa el primer numero")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero")
        num2 = int(num2)
        print("el numero de la resta es:",num1-num2)

    elif opcion == "3"

        print("grasias por usar la caluladora")
        break

    else:

        print("opcion incorecta.intenta de nuevamente")



print("==============================")
print("        ¡hasta pronto!        ")
print("==============================")