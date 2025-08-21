def capitalizar_titulo(texto):
    """Convierte la primera letra de cada palabra a mayúscula."""
    return " ".join(palabra.capitalize() for palabra in texto.split())

if __name__ == "__main__":
    entrada = input("Escribe un título en minúsculas: ")
    resultado = capitalizar_titulo(entrada)
    print("Resultado capitalizado:", resultado)
