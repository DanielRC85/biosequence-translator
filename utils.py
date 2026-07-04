"""
utils.py
---------

Funciones auxiliares para el análisis de secuencias biológicas.
"""


def gc_content(sequence: str) -> float:
    """
    Calculate GC percentage.
    """
    sequence = sequence.upper()

    if not sequence:
        return 0.0

    gc = sequence.count("G") + sequence.count("C")

    return round((gc / len(sequence)) * 100, 2)


def at_content(sequence: str) -> float:
    """
    Calculate AT percentage.
    """
    sequence = sequence.upper()

    if not sequence:
        return 0.0

    at = sequence.count("A") + sequence.count("T")

    return round((at / len(sequence)) * 100, 2)


def stop_codons(amino_acids: list[str]) -> int:
    """
    Count STOP codons.
    """
    return amino_acids.count("Stop")


def sequence_summary(
    dna: str,
    rna: str,
    codons: list[str],
    amino_acids: list[str]
) -> dict:

    """
    Return sequence statistics.
    """

    return {

        "DNA Length": len(dna),

        "RNA Length": len(rna),

        "Codons": len(codons),

        "Amino Acids": len(amino_acids),

        "GC Content": gc_content(dna),

        "AT Content": at_content(dna),

        "Stop Codons": stop_codons(amino_acids)

    }