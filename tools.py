def calculator(expression: str) -> str:
    """
    Vyhodnotí jednoduchý matematický výraz a vrátí výsledek jako řetězec. Příklady výstupu: "15*23", "100/4", "(2+3)*5"
    """
    try:
        result=eval(expression)
        return f"Výsledek: {result}"
    except Exception as e:
        return f"Chyba při výpočtu: {e}"