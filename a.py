from openai import OpenAI
# from a1 import api_key
client = OpenAI(api_key = "")


response = client.responses.create(
    model="gpt-5",
    input="generate a python code to merge pdfs and return to a file use and use with open(given pdf files ) "
  
)
# print(a)
print(response.output_text)
