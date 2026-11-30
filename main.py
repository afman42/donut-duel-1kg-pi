"""Write a deterministic, compact donut recipe using the standard library."""

import os


text = """Crisp, cloud-soft donuts
1 kg high-protein flour, 11 g instant yeast, 110 g sugar, 150 g beaten egg (no shells), 420 g whole milk, 90 g soft unsalted butter, 18 g salt.
1. Mix flour, egg and milk (25°C); cover and rest 25 min.
2. At 24-26°C, knead in yeast, sugar and salt 5 min; add butter gradually; hand-knead 15-20 min until a piece stretches thin.
3. Cover; rise at 26°C 60-90 min, until doubled. Pat out to 15 mm; cut 8 cm rings with 3 cm holes. Reroll scraps once.
4. Cover; proof at 26°C 35-50 min until puffy; a light dent returns slowly.
5. Half-fill a deep pot with 5 cm neutral oil; fry at 175°C, 75-90 sec/side, until golden. Drain on a rack.
Toppings: Toss warm donuts in 100 g sugar + 2 tsp cinnamon; or dip cooled tops in 200 g icing sugar + 35 g milk + 1 tsp vanilla.
Tips: 1) Avoid grease: check 175°C with a thermometer; fry 2-3 at once. 2) For full rise, trust puffiness over times; lift gently. 3) For softness, avoid extra flour; store airtight once cool."""

assert 1 <= len(text) <= 1000
os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8', newline='') as output:
    output.write(text)

if __name__ == '__main__':
    print(f'{len(text)} characters written to /output/entry.txt')
