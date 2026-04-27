# Drug-interaction-checker
A Python web app that checks drug-drug interactions and compound information using PubChem and OpenFDA

## About
This tool allows users to input two drug names and instantly retrieve: 
- Chemical compound information from NIH's PubChem database
- Known drug interaction warnings from the FDA's drug database

Built by a Life sciences student at Queen's University with an interest in pharmacology

## Features
- search any two drugs by name
- Chemical data (molecular formula, weight, structure) via PubChem
- Real-time interaction/safety warnings via OpenFDA
- Clean, simple web interface
- No API key required

## Tech Stack
- Python
- flask
- OpenFDA API
- HTML/CSS

## Installation
1. Clone the repository
git clone https://github.com/YOUR-USERNAME/drug-interaction-checker.git

2. Install dependencies
pip install -r requirements.txt

3. Run the app
python app.py

4. Open your browser and go to http://localhost:5000

## How to Use
1. Enter the first drug name
2. Enter the second drug name
3. Click **Check interactions**
4. View any known interactions

## Data Source
- [PubChem API](https://pubchem.ncbi.nlm.nih.gov/docs/pug-rest)
- [OpenFDA Drug API](https://open.fda.gov/apis/drug/)

## License 
MIT
