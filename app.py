import time
import streamlit as st

from styles import CUSTOM_CSS
from translator import translate_sequence
from utils import sequence_summary

# --------------------------------------------------
# Page
# --------------------------------------------------

st.set_page_config(
    page_title="BioSequence Translator",
    page_icon="🧬",
    layout="wide"
)

st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# --------------------------------------------------
# Hero
# --------------------------------------------------

st.markdown("""
<div class="hero">
    <h1>🧬 BioSequence Translator</h1>
    <p>DNA → RNA → Codons → Amino Acids</p>
    <div class="dna">
        🧬 ⟷ 🧬 ⟷ 🧬
    </div>
</div>
""", unsafe_allow_html=True)

st.write("")

sequence = st.text_area(
    "Enter a DNA sequence",
    height=180,
    placeholder="Example:\nATGGCCATTGTAATGGGCCGCTGAAAGGGTGCCCGATAG"
)

analyze = st.button(
    "🧪 Analyze Sequence",
    use_container_width=True
)

if analyze:

    if sequence.strip() == "":
        st.warning("Please enter a DNA sequence.")
        st.stop()

    with st.spinner("Analyzing DNA..."):
        time.sleep(1)

        try:

            result = translate_sequence(sequence)

        except Exception:

            st.error("Invalid DNA sequence.")
            st.stop()

    summary = sequence_summary(
        result["dna"],
        result["rna"],
        result["codons"],
        result["amino_acids"]
    )

    st.success("Analysis completed successfully.")

    st.divider()

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("DNA Length", summary["DNA Length"])
    c2.metric("RNA Length", summary["RNA Length"])
    c3.metric("Codons", summary["Codons"])
    c4.metric("Stop Codons", summary["Stop Codons"])

    c5, c6 = st.columns(2)

    c5.metric("GC %", f'{summary["GC Content"]}%')
    c6.metric("AT %", f'{summary["AT Content"]}%')

    st.divider()

    a, b = st.columns(2)

    with a:

        st.markdown("""
<div class="card">
<h3>🧬 DNA</h3>
</div>
""", unsafe_allow_html=True)

        st.code(result["dna"])

        st.markdown("""
<div class="card">
<h3>🧪 RNA</h3>
</div>
""", unsafe_allow_html=True)

        st.code(result["rna"])

    with b:

        st.markdown("""
<div class="card">
<h3>🧩 Codons</h3>
</div>
""", unsafe_allow_html=True)

        st.write(" | ".join(result["codons"]))

        st.markdown("""
<div class="card">
<h3>💪 Amino Acids</h3>
</div>
""", unsafe_allow_html=True)

        st.write(" → ".join(result["amino_acids"]))

    st.divider()

    report = f"""
BioSequence Translator Report

DNA
{result["dna"]}

RNA
{result["rna"]}

Codons
{' | '.join(result["codons"])}

Amino Acids
{' -> '.join(result["amino_acids"])}

Statistics

DNA Length: {summary["DNA Length"]}
RNA Length: {summary["RNA Length"]}
Codons: {summary["Codons"]}
Stop Codons: {summary["Stop Codons"]}
GC %: {summary["GC Content"]}
AT %: {summary["AT Content"]}
"""

    st.download_button(
        "📥 Download Report",
        report,
        file_name="biosequence_report.txt",
        mime="text/plain",
        use_container_width=True
    )

st.markdown(
"""
<div class="footer">
Built with ❤️ using Python + Streamlit<br>
SENA • BioSequence Translator v1.0
</div>
""",
unsafe_allow_html=True
)