
import socket
import threading

host = "127.0.0.1"
porta = 55000
nomes = {}
lock = threading.Lock()


def atender(connection, addr):
    with connection:
        try:
            connection.settimeout(5)
            with connection.makefile("r", encoding="utf-8") as file:
                msg = file.readline().strip()

            partes = msg.split("|")
            resposta = "ERROR|INVALID_REQUEST"

            if partes[0] == "REGISTER" and len(partes) == 5:
                nome, tipo, ip, port = partes[1:]

                if nome and tipo in ("TCP", "UDP") and port.isdigit() and 1024 <= int(port) <= 65535 and ip:
                    with lock:
                        nomes[nome] = (tipo, ip, int(port))

                    resposta = "OK|REGISTERED"
                    print("Registrado:", nome, tipo, ip, port)

            elif partes[0] == "LOOKUP" and len(partes) == 2:
                nome = partes[1]

                with lock:
                    dados = nomes.get(nome)

                if dados:
                    tipo, ip, port = dados
                    resposta = f"OK|{tipo}|{ip}|{port}"
                else:
                    resposta = "ERROR|NOT_FOUND"

                print("Consulta:", nome, resposta)

            connection.sendall((resposta + "\n").encode("utf-8"))

        except (OSError, UnicodeError, ValueError) as erro:
            print("Erro ao atender:", erro)


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((host, porta))
        s.listen()

        print("Servidor de nomes rodando em", host, porta, flush=True)

        while True:
            connection, addr = s.accept()
            threading.Thread(target=atender, args=(connection, addr), daemon=True).start()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Servidor encerrado")
