
import socket
import threading

host = "127.0.0.1"
porta = 55002
nome = "calculadora_udp"
nameserver = ("127.0.0.1", 55000)


def calcular(msg):
    partes = msg.split("|")

    if len(partes) != 4 or partes[0] != "CALC":
        return "ERROR|INVALID_REQUEST"

    op = partes[1]

    if op not in ("SOMA", "SUB", "MULT", "DIV"):
        return "ERROR|INVALID_OPERATION"

    try:
        num1 = float(partes[2])
        num2 = float(partes[3])
    except ValueError:
        return "ERROR|INVALID_NUMBER"

    if op == "SOMA":
        resultado = num1 + num2
    elif op == "SUB":
        resultado = num1 - num2
    elif op == "MULT":
        resultado = num1 * num2
    else:
        if num2 == 0:
            return "ERROR|DIVISION_BY_ZERO"
        resultado = num1 / num2

    return "OK|" + str(resultado)


def registrar():
    with socket.create_connection(nameserver, timeout=5) as conn:
        conn.settimeout(5)

        msg = f"REGISTER|{nome}|UDP|{host}|{porta}\n"
        conn.sendall(msg.encode("utf-8"))

        with conn.makefile("r", encoding="utf-8") as file:
            resp = file.readline().strip()

    if resp != "OK|REGISTERED":
        raise RuntimeError("Registro falhou: " + resp)

    print("Registro OK:", nome)


def atender(s, dados, addr):
    try:
        msg = dados.decode("utf-8")
        resposta = calcular(msg)
    except UnicodeError:
        resposta = "ERROR|INVALID_REQUEST"

    try:
        s.sendto(resposta.encode("utf-8"), addr)
        print("Atendido:", addr, resposta)
    except OSError as erro:
        print("Erro ao enviar:", erro)


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        s.bind((host, porta))

        registrar()
        print("Calculadora UDP pronta em", host, porta)

        while True:
            dados, addr = s.recvfrom(4096)
            threading.Thread(target=atender, args=(s, dados, addr), daemon=True).start()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Servidor UDP encerrado")
    except (OSError, RuntimeError) as erro:
        print("Falha:", erro)
