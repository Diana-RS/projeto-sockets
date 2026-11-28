import socket
import threading
import subprocess
import time
import sys

for porta in [55000, 55001]:
    pronto = threading.Event()

    def segurar():
        with socket.create_connection(("127.0.0.1", porta)) as conn:
            print("Conexao aberta na porta", porta)
            pronto.set()
            time.sleep(3)

    t = threading.Thread(target=segurar)
    t.start()
    pronto.wait()

    inicio = time.perf_counter()

    resp = subprocess.run(
        [sys.executable, "cliente_tcp.py", "SOMA", "10", "5"],
        capture_output=True,
        text=True
    )

    tempo = time.perf_counter() - inicio

    print(resp.stdout)
    print("Tempo total do segundo cliente:", round(tempo, 3), "segundos")
    print("Primeira conexao ainda ativa:", t.is_alive())
    print()

    t.join()
