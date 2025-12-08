from transformers import pipeline

# Load a pre-trained model for Named Entity Recognition (NER)
ner_pipeline = pipeline("ner", model="dbmdz/bert-large-cased-finetuned-conll03-english")

command = "Please bring me the red ball from the table"

# Run the command through the NER pipeline
entities = ner_pipeline(command)

# Process the entities to extract the relevant information
object_to_bring = None
location = None

for entity in entities:
    if entity['entity_group'] == 'MISC': # Miscellaneous entity
        if 'ball' in entity['word']:
            object_to_bring = entity['word']
    elif entity['entity_group'] == 'LOC': # Location entity
        if 'table' in entity['word']:
            location = entity['word']

print(f"Intent: bring (inferred)")
print(f"Object: {object_to_bring}")
print(f"Location: {location}")