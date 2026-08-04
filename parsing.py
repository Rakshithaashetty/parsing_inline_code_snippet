import sys
import json
import re

input_data = sys.stdin.read()
if input_data.endswith('\n'):
    input_data = input_data[:-1]

lines = input_data.split('\n')

results = []
for line in lines:
    processed = line.strip()

    # Convert `code` to <code>code</code>
    processed = re.sub(r'`([^`]+)`', r'<code>\1</code>', processed)

    result = {"html": processed}
    results.append(result)

print(json.dumps(results, separators=(',', ':')))