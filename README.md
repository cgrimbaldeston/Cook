# 🍳 Cook

**Cook** is a playful programming language for writing, sharing, and compiling recipes as *code*. Designed to bridge the gap between logical instructions and culinary creativity, Cook lets you define ingredients, steps, and techniques in a simple, readable syntax — and then turns that code into beautifully formatted natural-language recipes!

---

## Features

- **Ingredient Declarations**: Specify ingredients with units and amounts.
- **Step-based Instructions**: Organize your recipe into logical steps, each with detailed actions.
- **Variables and Expressions**: Store mixtures and intermediate results—combine and use them just like in a real kitchen!
- **Preheat & Appliance Commands**: Model common tasks and appliance settings.
- **Output Compilation**: Generate a pretty `.txt` recipe from your code, ready to share or print.

---

## Example

Here's what a Cook recipe file (`brownies.cook`) might look like:

```
ing flour(2, cups)
ing sugar(1.5, cups)
ing butter(1, cup)
ing cocoa(0.75, cups)
preheat(oven, 350, F)

step Mix dry ingredients
  dry_mix = mix(flour, sugar, cocoa)

step Combine wet ingredients
  melted_butter = heat(butter, 60, seconds)

step Make batter
  batter = mix(dry_mix, melted_butter)

step Bake
  bake(batter, 25, minutes)
```

And here’s what the output will look like:

```
=== Recipe ===

Ingredients:
- 2 cups flour
- 1.5 cups sugar
- 1 cup butter
- 0.75 cups cocoa

Preheat the oven to 350°F.

Step mix dry ingredients
→ Make dry_mix by mix together flour, sugar, cocoa.

Step combine wet ingredients
→ Make melted_butter by heat butter to 60 seconds.

Step make batter
→ Make batter by mix together dry_mix, melted_butter.

Step bake
→ bake batter for 25 minutes.
```

---

## Quickstart

```bash
python Cook/main.py -f brownies.cook --run
```

Flags:
- `-f` / `--filename`: Specify your recipe file.
- `-o` / `--output`: Print the program's parsed data.
- `-r` / `--run`: Generate a natural language recipe.

---

## Why Cook?

Because code and food are both better when you *share* them.

Bon appétit, and happy coding! 🍰

