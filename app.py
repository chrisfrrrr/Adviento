from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import json, base64, mimetypes
import streamlit as st
import streamlit.components.v1 as components

ROOT = Path(__file__).resolve().parent
st.set_page_config(page_title='24 días contigo ♡', page_icon='💌', layout='wide', initial_sidebar_state='collapsed')
st.markdown('''<style>header,footer,#MainMenu,[data-testid="stToolbar"],[data-testid="stDecoration"]{display:none!important}.block-container{padding:0!important;max-width:100%!important}iframe{display:block;border:0} .stApp{background:#381b26}</style>''', unsafe_allow_html=True)
config=json.loads((ROOT/'sorpresas.json').read_text(encoding='utf-8'))
now=datetime.now(ZoneInfo('America/Guatemala'))

def data_uri(path):
    return 'data:'+ (mimetypes.guess_type(path.name)[0] or 'application/octet-stream') + ';base64,'+base64.b64encode(path.read_bytes()).decode('ascii')

for day in config['days']:
    n=day['day']; unlock=datetime(config['year'],12,n,tzinfo=now.tzinfo)
    day['available']=now>=unlock
    if day['available']:
        folder=ROOT/'assets'/'fotos'/f'{n:02d}'
        day['photos']=[data_uri(p) for p in sorted(folder.glob('*')) if p.suffix.lower() in {'.jpg','.jpeg','.png','.webp'}]
    else:
        for k in ('title','message','link'): day.pop(k,None)
        day['photos']=[]
config['today']=now.isoformat()
config['next']=next((datetime(config['year'],12,d['day'],tzinfo=now.tzinfo).isoformat() for d in config['days'] if not d['available']),None)
payload=json.dumps(config,ensure_ascii=False).replace('<','\\u003c').replace('>','\\u003e').replace('&','\\u0026')
html=(ROOT/'calendario.html').read_text(encoding='utf-8').replace('__PAYLOAD__',payload)
components.html(html,height=1900,scrolling=True)
