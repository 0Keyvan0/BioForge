def generate_report(proteins):
    if not proteins:
        return "No valid proteins found."

    remaining = list(proteins)  
    lines = [
        "======= BioForge Analysis Report =======",
        "ID | Length | MW (kDa) | Strand",
    ]

    while remaining:
        heaviest = remaining[0]
        for protein in remaining[1:]:
            if protein["mw"] > heaviest["mw"]:  
                heaviest = protein

        kda = heaviest["mw"] / 1000
        lines.append(
            f"{heaviest['protein_id']} | {heaviest['length']} | {kda:.2f} | {heaviest['strand']}"
        )
        remaining.remove(heaviest)

    return "\n".join(lines)