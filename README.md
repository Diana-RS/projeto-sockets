
# Projeto de Sockets TCP/UDP

Projeto da disciplina CIN154 — Redes de Computadores (UFPE).

Implementação de um servidor de nomes e duas calculadoras, uma TCP e outra UDP, com operações de soma, subtração, multiplicação e divisão.

## Endereços e portas

| Componente | Endereço | Protocolo |
|---|---|---|
| Servidor de nomes | 127.0.0.1:55000 | TCP |
| Calculadora TCP | 127.0.0.1:55001 | TCP |
| Calculadora UDP | 127.0.0.1:55002 | UDP |

## Como executar

Abrir três terminais na pasta do projeto e iniciar os servidores nesta ordem, mantendo todos em execução.

**Terminal 1 — Servidor de nomes**
```powershell
py .\servidor_nomes.py
```

**Terminal 2 — Servidor TCP**
```powershell
py .\servidor_tcp.py
```

**Terminal 3 — Servidor UDP**
```powershell
py .\servidor_udp.py
```

Em outro terminal, executar os clientes:

```powershell
py .\cliente_tcp.py SOMA 10 5
py .\cliente_udp.py SOMA 10 5
py .\cliente_inexistente.py
```

As operações disponíveis são `SOMA`, `SUB`, `MULT` e `DIV`.

## Teste de concorrência

Com os servidores ativos:

```powershell
py .\teste_concorrencia.py
```

Para encerrar os servidores, pressionar `Ctrl + C` em cada terminal.
