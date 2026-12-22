# Transit Lab
A student learning project on transit photometry, by a B.Sc. Physics undergraduate.

It uses synthetic data only, with known transit timing. It does not detect planets.
The initial code was written with AI assistance and I am studying it line by line.

- `src/milestone1.py`: remove a slow trend and measure a transit depth
- `src/exercise1.py`: compare box and V-shaped dips
- `notes/theory_notes.tex`: theory and limitations

## Run
```
pip install -r requirements.txt
python src/milestone1.py
python src/exercise1.py
```