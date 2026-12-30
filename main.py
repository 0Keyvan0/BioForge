# Module 5: Filter & Annotator
def filter_and_annotate(proteins):
    accepted = []
    for protein in proteins:
        if protein["length"] >= 4 and 500 <= protein["mw"] <= 200000:
            number = str(len(accepted) + 1)
            if len(number) == 1:
                number = "00" + number
            elif len(number) == 2:
                number = "0" + number

            protein["protein_id"] = "BFG_" + number
            accepted.append(protein)

    return accepted
