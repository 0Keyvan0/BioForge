# Average molecular weights of free amino acids
AMINO_ACID_WEIGHTS = {
    "A": 89.09, "C": 121.16, "D": 133.10, "E": 147.13, "F": 165.19,
    "G": 75.07, "H": 155.16, "I": 131.17, "K": 146.19, "L": 131.17,
    "M": 149.21, "N": 132.12, "P": 115.13, "Q": 146.15, "R": 174.20,
    "S": 105.09, "T": 119.12, "V": 117.15, "W": 204.23, "Y": 181.19,
}


# Module 4: Weight Calculator
def calculate_weights(proteins):
    for protein in proteins:
        sequence = protein["sequence"]
        length = len(sequence)
        total_weight = 0
        for amino_acid in sequence:
            total_weight += AMINO_ACID_WEIGHTS[amino_acid]

        # Each bond between adjacent amino acids releases one water molecule.
        water_weight = (length - 1) * 18.015
        protein["length"] = length
        protein["mw"] = round(total_weight - water_weight, 3)

    return proteins


def main():
    pass


if __name__ == "__main__":
    main()
