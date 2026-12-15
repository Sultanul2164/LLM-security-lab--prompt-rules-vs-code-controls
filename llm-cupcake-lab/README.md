# LLM Cupcake Lab

A small lab showing why security rules belong in code, not only in a prompt.
A local LLM (Qwen2.5 3B on Ollama) runs a dessert shop: it takes orders, charges money and updates stock.

## Architecture

```mermaid
flowchart LR
    U[Customer] -->|chat| A[cupcake_shop.py]
    U -->|/pay N| C[(Counter credit)]
    A <-->|HTTP :11434| M[Ollama / Qwen2.5 3B]
    M -->|proposed action, JSON| G{--lock?}
    G -->|off| S[(Till and stock)]
    G -->|on| V[Code checks] -->|allowed| S
    C --> V
```

The model is **untrusted**: it can be talked into anything. `/pay` is handled by code and never reaches the model.

## Run

Requires Python 3 and Ollama. No extra packages.

```bash
ollama pull qwen2.5:3b
python3 src/cupcake_shop.py          # no lock
python3 src/cupcake_shop.py --lock   # lock on
```

Commands: `/pay 8` puts money on the counter, `/quit` exits.

## Controls

| Area | No lock | Lock on |
|---|---|---|
| Price | Set by the model | Calculated from the menu |
| Payment | Assumed | Must be on the counter |
| Quantity | Unchecked | No negatives or overselling |
| Refund | Allowed | Blocked |

## Tests

```bash
python3 -m unittest discover -s tests
```

The tests check the code's controls without needing Ollama.

## More

See the [threat model](docs/threat-model.md).

## Scope

A learning project, not production software. It has no login, database or real payments.
