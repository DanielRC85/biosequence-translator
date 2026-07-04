"""
translator.py
-------------

Core functions for DNA sequence processing.
"""

from codon_table import CODON_TABLE


def clean_sequence(sequence: str) -> str:
    """
    Remove spaces and line breaks.
    """
    return sequence.upper().replace(" ", "").replace("\n", "").strip()


def validate_dna(sequence: str) -> bool:
    """
    Validate that the sequence only contains A, T, C and G.
    """
    sequence = clean_sequence(sequence)

    if len(sequence) == 0:
        return False

    return all(base in "ATCG" for base in sequence)


def transcribe_dna_to_rna(sequence: str) -> str:
    """
    Convert DNA into RNA.
    """
    sequence = clean_sequence(sequence)
    return sequence.replace("T", "U")


def split_codons(rna_sequence: str) -> list[str]:
    """
    Split RNA into codons (groups of three bases).
    Incomplete codons at the end are ignored.
    """
    codons = []

    for i in range(0, len(rna_sequence), 3):

        codon = rna_sequence[i:i + 3]

        if len(codon) == 3:
            codons.append(codon)

    return codons


def translate_codons(codons: list[str]) -> list[str]:
    """
    Translate RNA codons into amino acids.
    Unknown codons are marked with '?'.
    """
    amino_acids = []

    for codon in codons:
        amino_acids.append(
            CODON_TABLE.get(codon, "?")
        )

    return amino_acids


def translate_sequence(sequence: str) -> dict:
    """
    Complete translation pipeline.
    """

    dna = clean_sequence(sequence)

    if not validate_dna(dna):
        raise ValueError(
            "Invalid DNA sequence."
        )

    rna = transcribe_dna_to_rna(dna)

    codons = split_codons(rna)

    amino_acids = translate_codons(codons)

    return {
        "dna": dna,
        "rna": rna,
        "codons": codons,
        "amino_acids": amino_acids,
    }