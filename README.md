# 🧬 BioSequence Translator

A web application developed in **Python** using **Streamlit** that receives a DNA sequence, transcribes it into RNA, splits it into codons, and translates those codons into their corresponding amino acid sequence.

---

## 🚀 Features

- ✅ DNA sequence validation
- ✅ DNA → RNA transcription
- ✅ RNA codon generation
- ✅ Amino acid translation
- ✅ Sequence statistics
- ✅ Downloadable analysis report
- ✅ Professional web interface built with Streamlit

---

## 🛠 Technologies

- Python 3.14
- Streamlit
- Git
- GitHub

---

## 📦 Project Structure

```text
biosequence-translator/
│
├── app.py                 # Streamlit interface
├── translator.py          # DNA translation logic
├── codon_table.py         # Genetic codon table
├── utils.py               # Statistics
├── styles.py              # Custom CSS
├── requirements.txt
├── README.md
├── LICENSE
└── assets/
```

---

## ▶️ Installation

Clone the repository:

```bash
git clone https://github.com/DanielRC85/biosequence-translator.git
cd biosequence-translator
```

Create the virtual environment:

```bash
py -m venv .venv
```

Activate it:

### Windows PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
```

### Git Bash

```bash
source .venv/Scripts/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

---

## 🧬 Example

### DNA

```text
ATGGCCATTGTAATGGGCCGCTGAAAGGGTGCCCGATAG
```

↓

### RNA

```text
AUGGCCAUUGUAAUGGGCCGCUGAAAGGGUGCCCGAUAG
```

↓

### Codons

```text
AUG | GCC | AUU | GUA | AUG | GGC | CGC | UGA | AAG | GGU | GCC | CGA | UAG
```

↓

### Amino Acids

```text
Met → Ala → Ile → Val → Met → Gly → Arg → Stop → Lys → Gly → Ala → Arg → Stop
```

---

## 📊 Output

The application displays:

- DNA sequence
- RNA sequence
- Codons
- Amino acid sequence
- DNA length
- RNA length
- GC percentage
- AT percentage
- Number of codons
- Number of stop codons

It also allows downloading the analysis as a text report.

---

## 👨‍💻 Author

**Daniel Augusto Romero Cortés**

SENA — Software Analysis and Development

2026