"""Gestion de l'historique de conversation."""


def add_message(history, role, content):
    history.append({"role": role, "content": content})


def build_messages(history, system_prompt):
    """Ajoute le prompt système en tête de l'historique."""
    system = [{"role": "system", "content": system_prompt}] if system_prompt.strip() else []
    return system + history


def to_text(history):
    """Met la conversation au format TXT."""
    names = {"user": "Vous", "assistant": "Assistant"}
    return "\n\n".join(f"{names[m['role']]} : {m['content']}" for m in history)
