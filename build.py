# Rigenera index.html da template.html + giochi.json
# Uso: python3 build.py
import json
data=json.load(open('giochi.json',encoding='utf-8'))
html=open('template.html',encoding='utf-8').read().replace('/*DATA*/',json.dumps(data,ensure_ascii=False)).replace('/*VER*/',str(int(__import__('time').time())))
open('index.html','w',encoding='utf-8').write(html)
print(len(data),'giochi')
