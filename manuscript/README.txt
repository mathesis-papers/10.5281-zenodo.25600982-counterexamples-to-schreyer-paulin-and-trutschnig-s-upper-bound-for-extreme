Counterexamples to Schreyer, Paulin and Trutschnig's upper bound for extreme-value copulas
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Build with Tectonic 0.17.0
    tectonic --untrusted note.tex
Alternatively run pdflatex note.tex twice. The bibliography is embedded.

Run the exact arithmetic with Python 3
    python3 check.py
The script checks the knots and three polynomial identities for Theorem 2
by rational interpolation and computes the endpoint fractions.
Section 3 proves positivity on the whole interval. The Lean theorem
C2Kendall.result linked on page 5 proves the refutation using the endpoint.
Theorem 1 and Corollary 3 have written proofs.
