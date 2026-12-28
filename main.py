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


print("enter an id. . .")
line1 = input()
print("enter a sequence. . .")
line2 = input()
data = parse_input(line1, line2)
#print(data)
complement_data = Reverse_complement(data["sequence"])
#print(complement_data)
