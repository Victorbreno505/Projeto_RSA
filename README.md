# 🔐 Projeto RSA — Sistemas de Segurança

Trabalho desenvolvido para a disciplina de **Sistemas de Informação**  
Professor: **Carlos Euzébio**

> ⚠️ Sistema desenvolvido apenas para fins didáticos.

---

## 👥 Integrantes

| Nome | Módulo |
|------|--------|
| Adrian | Módulo A — Criptografia |
| David | Módulo A — Criptografia |
| Cesar | Módulo B — Descriptografia |
| Victor | Módulo B — Descriptografia |

---

## 📌 Sobre o projeto

Implementação do algoritmo de criptografia RSA feita do zero, sem uso de bibliotecas externas de criptografia — apenas o Python puro.

O projeto foi dividido em dois módulos:

- **Módulo A** — responsável por cifrar a mensagem usando a chave pública `(e, n)`
- **Módulo B** — responsável por decifrar a mensagem usando a chave privada `(d, n)`

---

## 🔑 Como funciona o RSA

O RSA é um algoritmo de criptografia baseado em chaves pública e privada.

- A chave pública `(e, n)` é compartilhada e usada para cifrar
- A chave privada `(d, n)` fica apenas com quem vai decifrar

**Fórmulas:**

Cifrar:    C = M^e mod n
Decifrar:  M = C^d mod n

## 📂 Arquivos

Projeto_RSA/
criptografia_RSA.py   # Módulo A — cifra a mensagem
DescifradorCaze.py    # Módulo B — decifra a mensagem

---

## ▶️ Como executar

**1. Clone o repositório**
```bash
git clone https://github.com/Victorbreno505/Projeto_RSA.git
```

**2. Execute o módulo desejado**

Criptografar:
```bash
python criptografia_RSA.py
```

Descriptografar:
```bash
python DescifradorCaze.py
```

**3. Insira os dados quando pedido**cifradorCaze.py
```

**3. Insira os dados quando pedido**

Digite o módulo 'n' da chave privada: 3233
Digite o expoente 'd' da chave privada: 2753
Cole a mensagem cifrada (ex: [1234, 5678, ...]): [...]

---

## 🛠️ Tecnologias

- Python 3
- Sem bibliotecas externas
