import re

# text = "my num is 9607152044"

# res = re.findall(r'\d+',text)
# print(res)

# print(re.findall("my",text))
# print(re.findall("nu",text))

# r'a*'
# r'a+'

# text = "python123 Java456 c++"

# print(re.findall(r'[A-Z]',text))
# print(re.[0-9])

# pat = r"python|Java"

# print(re.findall(pat,text))

# txt = "2025-12-16"
# pat = r"(\d{4})-(\d{2})-(\d{2})"

# res = re.search(pat,txt)

# txt = " cat categoty"

# print(re.findall(r'\bcat\b',txt))

text = "Python is easy. Pyhond is powerful"

print(re.search(r'Python',text))
print(re.split(r'\s+',text))