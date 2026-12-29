from codon_map import CODON_MAP


def find_orfs(complement_data):
    results = []

    dna_sequence = complement_data["forward"]
    strand_name = "forward"

    # Convert DNA to RNA
    rna_sequence = dna_sequence.replace("T", "U")

    # Check all three reading frames
    for frame in range(3):

        for i in range(frame, len(rna_sequence) - 2, 3):

            codon = rna_sequence[i:i + 3]

            if codon == "AUG":

                protein = ""
                found_stop = False

                # Translate until a stop codon is found
                for j in range(i, len(rna_sequence) - 2, 3):

                    current_codon = rna_sequence[j:j + 3]
                    amino_acid = CODON_MAP[current_codon]

                    if amino_acid == "STOP":
                        found_stop = True
                        break

                    protein += amino_acid

                if found_stop:
                    results.append({
                        "sequence": protein,
                        "strand": strand_name,
                        "start_pos": i
                    })

    return results
