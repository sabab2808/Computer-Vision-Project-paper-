# Rebuilding the paper

```bash
cd paper_build
pip install -r ../requirements.txt && npm install
mkdir -p eqs
python make_figs.py && python make_figs2.py     # figures 1-13 from ../results (+ ../demo/screenshots)
python make_eqs.py && python gen_dims.py        # equation images + figure sizes
node build.js                                   # IEEE_LFW_Report.docx (native Word equations)
EQ_MODE=img node build.js                       # pdfvariant.docx (equations as images, for PDF export)
```
Convert `pdfvariant.docx` to PDF with LibreOffice / Word. Fig. 2 is a schematic, not an experimental output.
