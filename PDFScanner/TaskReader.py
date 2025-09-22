import google.generativeai as genai
import json

# Configure your API key
genai.configure(api_key="Gemini API key here")

# The original, supported schema
output_schema = {
  "type": "object",
  "properties": {
    "stations": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "station_number": {
            "type": "integer"
          },
          "tasks": {
            "type": "array",
            "items": {
              "type": "string"
            }
          }
        },
        "required": ["station_number", "tasks"]
      }
    }
  }
}

# Your unstructured data
unstructured_data = """
St. Master 2 pls do this, Station master 3 do that,
St. Master 4, call me. St 1 needs cleaning.
St 4 Suck Dih
"""

model = genai.GenerativeModel('gemini-1.5-flash')
response = model.generate_content(
    f"Extract the station number and corresponding task from the following text and format it as JSON according to the provided schema:\n\n{unstructured_data}",
    generation_config={
        "response_mime_type": "application/json",
        "response_schema": output_schema
    }
)

# Access the structured output and parse it
structured_output_raw = response.text
structured_data = json.loads(structured_output_raw)

# Post-process the data into the desired format
final_output = {}
if 'stations' in structured_data:
    for station in structured_data['stations']:
        station_name = f"Station {station['station_number']}"
        tasks = station['tasks']
        final_output[station_name] = tasks

print(json.dumps(final_output, indent=2))