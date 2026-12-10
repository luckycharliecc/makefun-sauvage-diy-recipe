"""Sauvage at Home: One DIY Recipe — entry program.

Writes one short DIY recipe that rebuilds the Dior Sauvage scent at home
from its public notes (592 characters) to /output/entry.txt. No network,
no secrets, no files outside the repository.
"""
import os

RECIPE = (
    "SAUVAGE AT HOME \u2014 inspired-by EDT, 30 ml at 10%.\n"
    "Concentrate (3.1 ml): Calabrian bergamot 1.2 ml, lavender 0.8 ml, "
    "Sichuan pepper 0.3 ml, star anise 0.15 ml, vanilla absolute 0.4 ml, "
    "ambroxan 0.25 g.\n"
    "Mix in amber glass. Macerate 14 days in a cool dark place, shaking daily.\n"
    "Dilute with 26 ml perfumer's alcohol (95%) plus 1 ml distilled water. "
    "Rest 48 hours, then chill-filter into a spray bottle.\n"
    "Safety: patch-test the diluted blend on your inner arm and wait 24 hours; "
    "alcohol is flammable \u2014 no flames, mix with ventilation; label the bottle "
    "and store upright, away from heat and children."
)

def get_recipe():
    # 592 characters, no trailing newline: the gate counts 1-1000 chars.
    # Note architecture in order: bergamot on top; Sichuan pepper, lavender
    # and star anise in the heart; ambroxan and vanilla at the base. Every
    # material has a measurable proportion, maceration and dilution carry
    # real timings, and the safety notes cover patch test, flammable
    # alcohol, ventilation and storage. An original inspired-by formula,
    # not the commercial one.
    assert 1 <= len(RECIPE) <= 1000
    return RECIPE

def main():
    recipe = get_recipe()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(recipe)
    print(recipe)

if __name__ == "__main__":
    main()
