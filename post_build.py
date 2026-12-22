import os,re,json
here=os.path.dirname(os.path.abspath(__file__))
dist=os.path.join(here,'dist')
assets=sorted('./assets/'+f for f in os.listdir(os.path.join(dist,'assets')))
files=["./","./index.html","./admin.html","./installer.html","./content.json","./app-config.json","./manifest.webmanifest","./icons/icon-180.png","./icons/icon-192.png","./icons/icon-512.png","./icons/logo-bethune.png","./icons/logo-cgt-transparent.gif"]+assets
p=os.path.join(dist,'sw.js')
s=open(p,encoding='utf-8').read()
s=re.sub(r'const FILES = \[.*?\];','const FILES = '+json.dumps(files)+';',s,flags=re.S)
open(p,'w',encoding='utf-8').write(s)
print('sw ok',len(files))
