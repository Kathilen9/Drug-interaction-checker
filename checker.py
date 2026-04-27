import requests

def get_pubchem_data(drug_name):
    url = f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/{drug_name}/property/MolecularFormula,MolecularWeight,IUPACName/JSON"
    
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        props = data['PropertyTable']['Properties'][0]
        return {
            'formula': props.get('MolecularFormula', 'N/A'),
            'weight': props.get('MolecularWeight', 'N/A'),
            'iupac': props.get('IUPACName', 'N/A')
        }
    return None

def get_fda_interactions(drug_name):
    url = f"https://api.fda.gov/drug/label.json?search=drug_interactions:{drug_name}&limit=1"
    
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        results = data.get('results', [])
        if results:
            interactions = results[0].get('drug_interactions', ['No interactions found'])
            return interactions[0][:500]
    return "No interaction data found"

def check_interactions(drug1, drug2):
    drug1_data = get_pubchem_data(drug1)
    drug2_data = get_pubchem_data(drug2)
    interactions = get_fda_interactions(drug1)
    
    return {
        'drug1': {'name': drug1, 'data': drug1_data},
        'drug2': {'name': drug2, 'data': drug2_data},
        'interactions': interactions
    }
