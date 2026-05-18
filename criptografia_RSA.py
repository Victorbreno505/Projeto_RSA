# RSA - Criptografia (Módulo de Encriptação)

def encriptar_rsa(mensagem: str, e: int, n: int) -> list[int]:
    """
    Encripta uma string caractere por caractere usando a chave pública (e, n).
    Retorna uma lista de inteiros que deve ser repassada para a outra dupla.
    """
    cifrado = []
    for char in mensagem:
        m = ord(char) # Converte o caractere para inteiro
        
        # O valor m deve ser estritamente menor que n
        if m >= n:
            raise ValueError(f"O caractere '{char}' (valor {m}) excede o limite do n={n}.")
            
        c = pow(m, e, n) # c = m^e mod n
        cifrado.append(c)
        
    return cifrado

if __name__ == "__main__":
    # Chave Pública fornecida
    e = 17
    n = 3233

    # Recebe a mensagem do usuário
    texto = input("Digite a mensagem para encriptar: ")

    try:
        texto_cifrado = encriptar_rsa(texto, e, n)
        
        # Saída que será entregue para a equipe de decriptação
        print("\n--- Resultado ---")
        print("Entregue esta lista para a outra dupla:")
        print(texto_cifrado)

    except ValueError as erro:
        print(f"\nErro na encriptação: {erro}")