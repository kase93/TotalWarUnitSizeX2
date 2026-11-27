"""Double unit sizes and formation depth in a Total War export_descr_unit.txt.

Reads and writes latin-1 so the original EDU encoding is preserved.
Usage: python unit_size_x2.py
"""


def double_units_and_depth(
    input_file="export_descr_unit.txt",
    output_file="export_descr_unit_mod.txt",
):
    with open(input_file, "r", encoding="latin-1") as f:
        lines = f.readlines()

    out = []
    block = []
    in_unit = False

    for line in lines:
        stripped = line.strip()

        # Detect the start of a unit block
        if stripped.startswith("type"):
            if block:
                out.extend(process_block(block))
                block = []
            in_unit = True

        if in_unit:
            block.append(line)
        else:
            out.append(line)

    # Process the last block if the file ends right there
    if block:
        out.extend(process_block(block))

    with open(output_file, "w", encoding="latin-1") as f:
        f.writelines(out)

    print(f"Done. Modified file written to '{output_file}'.")


def process_block(block):
    # 1. Skip units that must not be rescaled (ships and siege)
    is_ship_or_siege = False

    for line in block:
        clean = line.strip()

        # Filter by category (ship or siege)
        if clean.startswith("category"):
            parts = clean.split()
            if len(parts) > 1 and parts[1].lower() in ["ship", "siege"]:
                is_ship_or_siege = True
                break

        # Filter siege engines and artillery
        if clean.startswith("engine"):
            is_ship_or_siege = True
            break

    # Ships and artillery are returned untouched
    if is_ship_or_siege:
        return block

    # 2. Rewrite soldier and formation
    modified = []

    for line in block:
        clean = line.strip()

        # 'soldier': double the men, capped at 240 (the engine limit noted in the EDU)
        if clean.startswith("soldier"):
            # EDU format: soldier <model_name>, <count>, <extras>, <mass>
            parts = [p.strip() for p in clean.split(",")]
            if len(parts) >= 2:
                # The second field holds the number of men (e.g. 'soldier hastati', '60')
                men = int(parts[1])
                parts[1] = str(min(men * 2, 240))  # cap at 240
                line = ", ".join(parts) + "\n"

        # 'formation': double the default depth
        elif clean.startswith("formation"):
            # EDU format: formation <side>, <long>, <side_tight>, <long_tight>, <rows>, <formations>
            parts = [p.strip() for p in clean.split(",")]
            if len(parts) >= 5:
                # The 5th value (index 4) is the default number of rows / depth
                rows = int(parts[4])
                parts[4] = str(rows * 2)
                line = ", ".join(parts) + "\n"

        modified.append(line)

    return modified


if __name__ == "__main__":
    double_units_and_depth()
