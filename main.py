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
    
print("enter an id. . .")
line1 = input()
print("enter a sequence. . .")
line2 = input()
data = parse_input(line1, line2)
#print(data)
complement_data = Reverse_complement(data["sequence"])
#print(complement_data)
