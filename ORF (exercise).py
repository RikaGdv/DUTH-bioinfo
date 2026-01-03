ORFS = []

while True:
    seq = input("Enter the DNA sequence (or press Enter to quit): ").upper()

    if not seq:
        print("No sequence entered. Exiting program.")
        break

    length = len(seq)
    start_codon = "ATG"
    stop_codons = ["TAA", "TAG", "TGA"]
    start_pos = seq.find(start_codon)

    if start_pos == -1:
        print("Invalid ORF: no start codon.")
    else:
        stop_pos = -1
        for i in range(start_pos + 3, length - 2, 3):
            codon = seq[i:i+3]
            if codon in stop_codons:
                stop_pos = i
                break

        if stop_pos == -1:
            print("Invalid ORF: no stop codon.")
        else:
            valid_orf = seq[start_pos:stop_pos + 3]
            ORFS.append(valid_orf)
            print("Valid ORF!")
            print("Start codon at position:", start_pos + 1)
            print("Stop codon at position:", stop_pos + 1)
            print("The ORF is", valid_orf)

    print("-" * 50)

if ORFS:
    print("\n--- All valid ORFs collected ---")
    for i, orf in enumerate(ORFS, 1):
        print(f"{i}: {orf}")
else:
    print("No valid ORFs were entered.")
