
def validate_inputs(data):
    required_fields = ["name", "adresse", "projekt_id", "wechselrichter", "speicher"]
    for field in required_fields:
        if field not in data or not data[field]:
            return False
    return True
