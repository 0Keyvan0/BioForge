
from codon_map import CODON_MAP
# Module 1:
def parse_input(line1, line2):
    if type(line1) != str or type(line2) != str:
        return None
    #-----------cleaning inputs
    id = line1.strip()
    sequence = line2.upper().strip()
    for i in range(len(sequence)):
        if sequence[i] != "G" and sequence[i] != "C" and sequence[i] != "T" and sequence[i] != "A":
            sequence = sequence.replace(sequence[i], " ")
    sequence = sequence.replace(" ", "")
    #----------id/sequence validation check
    if not id.startswith(">") or id.replace(">", "") == "" or sequence == "":
        return None
      
    id = id.replace(">", "")    
    parsed_data = {"id": id, "sequence": sequence}
    return parsed_data

# Module 2:
def Reverse_complement(forward):
    reverse_complement = forward
    char_list = []
    for i in range(len(reverse_complement)):
        if reverse_complement[i] == "T":
            char_list.append("A")
        elif reverse_complement[i] == "A":
            char_list.append("T")
        elif reverse_complement[i] == "G":
            char_list.append("C")
        else:
            char_list.append("G")

    char_list.reverse()
    reverse_complement = "".join(char_list)
    complement_data = {"forward": forward, "reverse_complement": reverse_complement}
    
    return complement_data

# Module 3:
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
  
  
#module 6:generate_report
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

print("enter an id. . .")
line1 = input()
print("enter a sequence. . .")
line2 = ""
sequence = input()
while sequence != "":
    line2 += sequence
    sequence = input()

data = parse_input(line1, line2)
if data != None:
    #print(data)
    complement_data = Reverse_complement(data["sequence"])
    #print(complement_data)
    proteins = find_orfs(complement_data)
    #print(proteins)
    proteins = calculate_weights(proteins)
    #print(proteins)
    accepted_proteins = filter_and_annotate(proteins)
    #print(accepted_proteins)
    print(generate_report(accepted_proteins))
    #generated_report
else:
    print("Invalid FASTA input")
