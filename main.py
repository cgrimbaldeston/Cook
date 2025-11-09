import sys
import re
import os

def parse_flags():
    filename = None
    outputFlag = False
    runFlag = False

    # Handle filename flag
    if "-f" in sys.argv:
        filename = sys.argv[sys.argv.index("-f") + 1]
    elif "--filename" in sys.argv:
        filename = sys.argv[sys.argv.index("--filename") + 1]

    # Optional flags
    if "-o" in sys.argv or "--output" in sys.argv:
        outputFlag = True
    if "-r" in sys.argv or "--run" in sys.argv:
        runFlag = True

    if not filename:
        print("Error: No filename flag provided. Use -f or --filename.")
        sys.exit(1)
    return filename, outputFlag, runFlag

def split_args(s):
    args, depth, current = [], 0, ""
    for char in s:
        if char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
        elif char == "," and depth == 0:
            args.append(current.strip())
            current = ""
            continue
        current += char
    if current:
        args.append(current.strip())
    return args

def parse_expression(expr):
    expr = expr.strip()

    # Handle “bake A(30, minutes)” or “mix(flour, sugar)”
    match = re.match(r'^([a-zA-Z_][a-zA-Z0-9_]*)(?:\s+([a-zA-Z_][a-zA-Z0-9_]*))?\s*\((.*)\)$', expr)
    if match:
        func_name = match.group(1)
        first_arg = match.group(2)
        inner = match.group(3)
        args = split_args(inner)
        if first_arg:
            args = [first_arg] + args
        parsed_args = [parse_expression(a) for a in args]
        return {"type": "call", "function": func_name, "args": parsed_args}

    return {"type": "identifier", "value": expr}

def parseline(code):
    ingredients = []
    variables = {}
    preheat_settings = None
    steps = []
    current_step = None

    for line in code.split('\n'):
        line = line.rstrip()
        if not line or line.startswith('#'):
            continue

        if line.startswith('var'):
            name_part, expr_part = line[3:].split('=', 1)
            var_name = name_part.strip()
            expr = expr_part.strip()
            variables[var_name] = parse_expression(expr)

        elif line.startswith('ing'):
            start = line.find('(')
            after_ing = line[3:start].strip()
            ingredient = after_ing
            end = line.find(')')
            quantity, measurement = None, None
            if start != -1 and end != -1:
                params = [p.strip() for p in line[start+1:end].split(',')]
                if len(params) == 2:
                    quantity, measurement = params
            ingredients.append({
                "ingredient": ingredient,
                "quantity": quantity,
                "measurement": measurement
            })

        elif line.startswith('preheat'):
            start, end = line.find('('), line.find(')')
            args = [a.strip() for a in line[start+1:end].split(',')]
            if len(args) == 3:
                preheat_settings = {
                    "appliance": args[0],
                    "temperature": args[1],
                    "unit": args[2]
                }

        elif line.startswith('step'):
            current_step = {"title": line.strip(), "actions": []}
            steps.append(current_step)

        elif current_step and line.startswith(" "):
            action = line.strip()
            if "=" in action:
                var_name, expr = [x.strip() for x in action.split("=", 1)]
                current_step["actions"].append({
                    "type": "assignment",
                    "target": var_name,
                    "expression": parse_expression(expr)
                })
            else:
                current_step["actions"].append(parse_expression(action))

    return {
        "ingredients": ingredients,
        "variables": variables,
        "preheat": preheat_settings,
        "steps": steps
    }

def expr_to_text(expr):
    """Convert an expression AST into natural text."""
    if expr["type"] == "identifier":
        return expr["value"]
    elif expr["type"] == "call":
        args_text = [expr_to_text(a) for a in expr["args"]]
        func = expr["function"]
        if func == "mix":
            return f"mix together {', '.join(args_text)}"
        elif func == "bake":
            return f"bake {args_text[0]} for {args_text[1]} {args_text[2]}"
        elif func == "heat":
            return f"heat {args_text[0]} to {args_text[1]} {args_text[2]}"
        else:
            return f"{func}({', '.join(args_text)})"
    return str(expr)

def run_recipe(data, filename):
    """Generate a natural language recipe and save it to a .txt file."""
    lines = []
    lines.append("=== Recipe ===\n")

    if data["ingredients"]:
        lines.append("Ingredients:\n")
        for ing in data["ingredients"]:
            lines.append(f"- {ing['quantity']} {ing['measurement']} {ing['ingredient']}")
        lines.append("")

    if data["preheat"]:
        p = data["preheat"]
        lines.append(f"Preheat the {p['appliance']} to {p['temperature']}°{p['unit']}.")
        lines.append("")

    for step in data["steps"]:
        lines.append(step["title"].capitalize())
        for action in step["actions"]:
            if action["type"] == "assignment":
                desc = expr_to_text(action["expression"])
                lines.append(f"→ Make {action['target']} by {desc}.")
            elif action["type"] == "call":
                lines.append(f"→ {expr_to_text(action)}.")
        lines.append("")

    text_output = "\n".join(lines)
    out_file = os.path.splitext(filename)[0] + "_recipe.txt"
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(text_output)
    print(f"Recipe written to: {out_file}")

def compile():
    filename, outputFlag, runFlag = parse_flags()
    print(f"Compiling file: {filename}")
    try:
        with open(filename, 'r') as file:
            code = file.read()
            parsed = parseline(code)
        print("File contents:")
        print(code)
        if outputFlag:
            print("Output:")
            print(parsed)
        if runFlag:
            run_recipe(parsed, filename)
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        sys.exit(1)

if __name__ == "__main__":
    compile()
