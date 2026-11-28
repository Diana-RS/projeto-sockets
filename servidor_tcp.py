
import socket
import threading

host = "127.0.0.1"
porta = 55001
nome = "calculadora_tcp"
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

        msg = f"REGISTER|{nome}|TCP|{host}|{porta}\n"
        conn.sendall(msg.encode("utf-8"))

        with conn.makefile("r", encoding="utf-8") as file:
            resp = file.readline().strip()

    if resp != "OK|REGISTERED":
        raise RuntimeError("Registro falhou: " + resp)

    print("Registro OK:", nome)


def atender(conn, addr):
    with conn:
        try:
            conn.settimeout(5)

            with conn.makefile("r", encoding="utf-8") as file:
                msg = file.readline().strip()

            resposta = calcular(msg)
            conn.sendall((resposta + "\n").encode("utf-8"))

            print("Atendido:", addr, resposta)

        except (OSError, UnicodeError, ValueError) as erro:
            print("Erro no cliente:", erro)


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((host, porta))
        s.listen()

        registrar()
        print("Calculadora TCP pronta em", host, porta)

        while True:
            conn, addr = s.accept()
            threading.Thread(target=atender, args=(conn, addr), daemon=True).start()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Servidor TCP encerrado")
    except (OSError, RuntimeError) as erro:
        print("Falha:", erro)
