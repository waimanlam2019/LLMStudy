from json import JSONDecodeError

from openai import OpenAI
import json
import re
import yaml
import os

config_path = os.path.join(os.path.dirname(__file__), "..", "..", "config", "config.yaml")
with open(config_path, "r") as f:
    config = yaml.safe_load(f)

api_key = config["api"]["key"]
api_endpoint = config["api"]["endpoint"]

print("AI Endpoint: " +api_endpoint)

client = OpenAI(api_key=api_key, base_url=api_endpoint)

print("Testing deepseek api...")
response = client.chat.completions.create(
    model="deepseek-chat",
    messages=[
        {"role": "system", "content": "You are a helpful assistant"},
        {"role": "user", "content": "Return a raw json string which is a Person with three properties 'name', 'gender' and 'age'\n" +
         "Example: {\"name\": \"John Doe\", \"gender\": \"male\", \"age\": 30}\n"+
         "Include some random text before and after the json"},
    ],
    stream=False
)

raw = response.choices[0].message.content
print('Raw response:' + raw)
try:
    match = re.search(r'{.*}', raw, re.DOTALL)
    if match:
        json_str = match.group(0)
        print(json.loads(json_str))
    else:
        raise ValueError("No JSON object found in response")
except JSONDecodeError:
    print("Error decoding deepseek returned json")