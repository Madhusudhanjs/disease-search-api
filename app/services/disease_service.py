from app.data.diseases import DISEASES

def search_diseases(query: str):
    query = query.lower().strip()
    results = []

    for disease in DISEASES:
        if query in disease["disease"].lower():
            results.append(disease)

    return results
