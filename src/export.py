import json


def export(recipes):
    return json.dumps(recipes)


def export_csv(recipes):
    return '\n'.join(recipes)
