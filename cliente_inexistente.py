
import socket

nameserver = ("127.0.0.1", 55000)


def main():
    with socket.create_connection(nameserver, timeout=5) as conn:
        conn.settimeout(5);
        conn.sendall(b"LOOKUP|servico_inexistente\n")

        with conn.makefile("r", encoding="utf-8") as file:
            resp = file.readline().strip()

    if resp == "ERROR|NOT_FOUND":
        print("Serviço não encontrado (erro tratado)")
    else:
        print("Resposta inesperada:", resp)


if __name__ == "__main__":
    try:
        main()
    except (OSError, UnicodeError) as erro:
        print("Erro na consulta:", erro)
