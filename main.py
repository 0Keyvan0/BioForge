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
    reverse_complement = forward.copy()
    
line1 = input()
line2 = input()
data = parse_input(line1, line2)
#print(data)