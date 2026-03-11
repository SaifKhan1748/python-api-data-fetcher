import requests

url=f"https://api.restful-api.dev/objects"
print(url)

c=requests.get(url)

data=c.json()

added=[]

for item in data:
    added.append(f"id: {item['id']}\nName: {item['name']}\nFeatures: {item['data']}")

file_path = "output_file.txt"

try:
    with open(file_path, 'w') as f:
        f.write('\n'.join(added))
    print(f"Data successfully written to {file_path}")
except IOError as e:
    print(f"An error occurred: {e}")





