import json

from jsonschema import validate

def validate_schema(responce_json, schema_path):
    with open(schema_path) as file:
        schema = json.load(file)
    validate(instance=responce_json, schema=schema)
    