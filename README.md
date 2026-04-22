# Vibe Coding — Úkol 1: LLM API s tool use

Jednoduchý Python skript, který demonstruje **tool use** (function calling) s Anthropic Claude API. Skript:

1. Pošle Claudovi dotaz spolu s popisem dostupných nástrojů.
2. Claude se rozhodne použít nástroj `calculator` (Python funkce, která vyhodnotí matematický výraz).
3. Skript nástroj spustí a výsledek pošle zpět Claudovi.
4. Claude vrátí finální textovou odpověď s použitým výpočtem.

## Struktura projektu

- `main.py` — hlavní skript: volá API, zpracovává tool use smyčku
- `tools.py` — definice Python funkce `calculator`
- `.env` — API klíč (není v repu, je v `.gitignore`)
- `requirements.txt` — seznam závislostí
- `.gitignore` — ignorované soubory (venv, .env, __pycache__)

## Použité technologie

- Python 3.13
- Anthropic Python SDK
- python-dotenv

## Autor

Adam Kuchař: adamkuchar.ak@gmail.com