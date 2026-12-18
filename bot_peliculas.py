def bot_peliculas():
    print("¡Bienvenido al bot de películas favoritas!")

    peliculas = input("¿Cuál es tu película favorita?")

    if not peliculas:
        print("No escribiste ninguna peli... ¡Intenta de nuevo!")
    else:
        print(f"{peliculas} es una muy buena elección. ¡Disfruta tu peli favorita una y otra vez!")

if __name__ == "__main__":
    bot_peliculas()



