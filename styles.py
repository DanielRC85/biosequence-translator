"""
styles.py
----------

CSS personalizado para la aplicación BioSequence Translator.
"""

CUSTOM_CSS = """
<style>

/* -------------------------
   Fondo general
------------------------- */

.stApp{
    background: linear-gradient(180deg,#06131f,#0d2233);
}

/* -------------------------
   Header
------------------------- */

.hero{
    text-align:center;
    padding:30px;
    border-radius:18px;
    background:linear-gradient(90deg,#0b4f6c,#146c94,#19a7ce);
    color:white;
    margin-bottom:25px;
    box-shadow:0 10px 25px rgba(0,0,0,.35);
}

.hero h1{
    font-size:40px;
    margin-bottom:8px;
}

.hero p{
    font-size:18px;
    opacity:.9;
}

/* -------------------------
   DNA Animation
------------------------- */

.dna{
    font-size:26px;
    letter-spacing:6px;
    animation:float 2s ease-in-out infinite;
    margin-top:12px;
}

@keyframes float{

    0%{
        transform:translateY(0px);
    }

    50%{
        transform:translateY(-8px);
    }

    100%{
        transform:translateY(0px);
    }

}

/* -------------------------
   Cards
------------------------- */

.card{

    background:#13293d;

    padding:18px;

    border-radius:14px;

    border-left:6px solid #19a7ce;

    margin-bottom:15px;

    box-shadow:0 4px 10px rgba(0,0,0,.25);

}

.card h3{

    color:white;

}

.card p{

    color:#d7e6f3;

}

/* -------------------------
   Footer
------------------------- */

.footer{

    text-align:center;

    color:#9bb6c9;

    margin-top:40px;

    font-size:14px;

}

</style>
"""