
import socket
import sys
import time

nameserver = ("127.0.0.1", 55000)


def buscar():
    with socket.create_connection(nameserver, timeout=5) as conn:
        conn.settimeout(5)
        conn.sendall(b"LOOKUP|calculadora_udp\n")

        with conn.makefile("r", encoding="utf-8") as file:
            line = file.readline().strip()

    partes = line.split("|")

    if len(partes) != 4 or partes[0] != "OK" or partes[1] != "UDP":
        raise ValueError("Problema na consulta: " + line)

    return partes[2], int(partes[3])


def main():
    if len(sys.argv) != 4:
        print("Uso: py cliente_udp.py SOMA 10 5")
        return

    op, num1, num2 = sys.argv[1:]
    endereco = buscar()

    print("Calculadora UDP:", endereco)

    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as conn:
        conn.settimeout(3)

        msg = f"CALC|{op.upper()}|{num1}|{num2}"

        inicio = time.perf_counter()
        conn.sendto(msg.encode("utf-8"), endereco)

        dados, origem = conn.recvfrom(4096)
        tempo = (time.perf_counter() - inicio) * 1000

    if origem != endereco:
        raise ValueError("Resposta veio de outro endereço")

    print("Resposta:", dados.decode("utf-8"))
    print(f"Tempo: {tempo:.6f} ms")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, UnicodeError) as erro:
        print("Erro UDP:", erro)
        sys.exit(1)
