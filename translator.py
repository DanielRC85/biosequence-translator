from codon_table import CODON_TABLE


def validate_dna(sequence: str) -> bool:
    sequence = sequence.upper().strip()
    return all(base in "ATCG" for base in sequence)


def transcribe_dna_to_rna(sequence: str) -> str:
    return sequence.upper().replace("T", "U")


def split_codons(rna_sequence: str) -> list[str]:
    return [
        rna_sequence[i:i + 3]
        for i in range(0, len(rna_sequence), 3)
        if len(rna_sequence[i:i + 3]) == 3
    ]


def translate_codons(codons: list[str]) -> list[str]:
    return [CODON_TABLE.get(codon, "?") for codon in codons]