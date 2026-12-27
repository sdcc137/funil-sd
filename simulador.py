#!/usr/bin/env python3
"""Simulador de terminal do fluxo SD Leggions (fluxo-sd.json).

Uso:
  python3 simulador.py              # conversa interativa
  python3 simulador.py --demo       # conversa de exemplo automatica
  printf '1\\n1\\nAna\\n...' | python3 simulador.py

O JSON e um fluxo generico em grafo. Nao e um arquivo comprovadamente
importavel direto no Typebot; veja README.md.
"""
import json
import os
import re
import sys
import unicodedata

BASE = os.path.dirname(os.path.abspath(__file__))
FLOW_PATH = os.path.join(BASE, "fluxo-sd.json")

DEMO_INPUTS = [
    "1",  # Site para minha empresa
    "1",  # Sim, quero ver a previa
    "Ana Paula",
    "Padaria Pão Dourado",
    "Caucaia/CE",
    "2",  # So Instagram
    "@padariapaodourado.exemplo",
    "Quero um site com cardápio, mapa e botão de WhatsApp",
    "2",  # Nas proximas semanas
    "1",  # WhatsApp
    "1",  # Sim, pode me chamar
]


def normalize(text):
    text = unicodedata.normalize("NFKD", text.lower().strip())
    return "".join(c for c in text if not unicodedata.combining(c))


def render(text, variables):
    def repl(match):
        value = variables.get(match.group(1), "")
        return value if value else "não informado"

    return re.sub(r"\{\{(\w+)\}\}", repl, text or "")


def load_flow():
    with open(FLOW_PATH, encoding="utf-8") as fh:
        return json.load(fh)


def run(inputs=None):
    flow = load_flow()
    nodes = flow["nodes"]
    variables = {name: "" for name in flow.get("variaveis", [])}
    transcript = []
    scripted = list(inputs) if inputs is not None else None

    def say(text):
        line = f"SD: {text}"
        print(line)
        transcript.append(line)

    def ask(prompt):
        if scripted is not None:
            if not scripted:
                raise EOFError("Entradas de exemplo acabaram antes do fim do fluxo.")
            answer = scripted.pop(0)
            print(f"Voce: {answer}")
            transcript.append(f"Voce: {answer}")
            return answer
        answer = input("Voce: ").strip()
        transcript.append(f"Voce: {answer}")
        return answer

    print("=== Simulador Funil SD Leggions ===")
    transcript.append("=== Simulador Funil SD Leggions ===")
    current = flow["start"]
    visited = 0
    while current:
        visited += 1
        if visited > 100:
            raise RuntimeError("Fluxo passou de 100 passos; possivel loop.")
        node = nodes[current]
        kind = node["type"]
        if kind in ("message", "summary"):
            say(render(node["text"], variables))
            current = node.get("next")
        elif kind == "input":
            say(render(node["text"], variables))
            answer = ask(node.get("placeholder", ""))
            while not answer:
                say("Preciso dessa resposta para continuar. Pode escrever de novo?")
                answer = ask(node.get("placeholder", ""))
            variables[node["variable"]] = answer
            current = node.get("next")
        elif kind == "choice":
            say(render(node["text"], variables))
            for i, option in enumerate(node["options"], 1):
                line = f"  {i}. {option['label']}"
                print(line)
                transcript.append(line)
            chosen = None
            while chosen is None:
                answer = ask("")
                if answer.isdigit() and 1 <= int(answer) <= len(node["options"]):
                    chosen = node["options"][int(answer) - 1]
                else:
                    wanted = normalize(answer)
                    for option in node["options"]:
                        if wanted and (
                            wanted in normalize(option["label"])
                            or wanted == normalize(option.get("value", ""))
                        ):
                            chosen = option
                            break
                if chosen is None:
                    say("Não entendi. Responda com o numero da opção.")
            if node.get("variable"):
                variables[node["variable"]] = chosen.get("value", chosen["label"])
            current = chosen.get("next")
        elif kind == "end":
            say(render(node["text"], variables))
            current = None
        else:
            raise ValueError(f"Tipo de no desconhecido: {kind} ({current})")

    print("\n=== Variáveis coletadas ===")
    transcript.append("\n=== Variáveis coletadas ===")
    for name in flow.get("variaveis", []):
        line = f"{name}: {variables.get(name) or 'não informado'}"
        print(line)
        transcript.append(line)
    return transcript, variables


if __name__ == "__main__":
    try:
        if "--demo" in sys.argv:
            run(DEMO_INPUTS)
        else:
            run()
    except (EOFError, KeyboardInterrupt) as exc:
        print(f"\nSimulacao encerrada: {exc}")
        sys.exit(1)
