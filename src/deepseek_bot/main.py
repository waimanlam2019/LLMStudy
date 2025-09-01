from json import JSONDecodeError

from openai import OpenAI
import json, re

client = OpenAI(api_key="dummykey", base_url="https://api.deepseek.com")

print("Testing deepseek api...")
response = client.chat.completions.create(
    model="deepseek-chat",
    messages=[
        {"role": "system", "content": "You are a helpful assistant"},
        {"role": "user", "content": "Return a raw json string which is a Person with three properties 'name', 'gender' and 'age'\n" +
         "Example: {\"name\": \"John Doe\", \"gender\": \"male\", \"age\": 30}\n"+
         "Do not return extra text other than the json"},
    ],
    stream=False
)

raw = response.choices[0].message.content
print('Raw response:' + raw)
try:
    match = re.search(r'\{.*\}', raw, re.DOTALL)
    if match:
        json_str = match.group(0)
        print(json.loads(json_str))
    else:
        raise ValueError("No JSON object found in response")
except JSONDecodeError:
    print("Error decoding deepseek returned json")