import streamlit as st
import streamlit.components.v1 as components
from PIL import Image, ImageOps
import io, base64, json, uuid
from pathlib import Path
from datetime import datetime

st.set_page_config(page_title='Advent Studio', page_icon='🎁', layout='wide')
THEMES = {'Elegante':['#102f27','#285849','#d9bb7c','#fff4dc'], 'Clásico':['#46151e','#8d303d','#edc782','#fff2df'], 'Romántico':['#542c43','#a95f80','#ffd4dc','#fff1f5'], 'Noche mágica':['#101d40','#304c80','#bdcffa','#f4f7ff'], 'Recuerdos':['#49382c','#87694f','#e7cba0','#fff5e5'], 'Villa navideña':['#153849','#387080','#f8d293','#fff5df']}

def fresh():
    return dict(id=uuid.uuid4().hex, title='24 días contigo', recipient='', subtitle='Una pequeña sorpresa cada día', year=datetime.now().year, theme='Elegante', snow=True, lock=True, shuffle=True, background='', days=[dict(title='', message='', photos=[], link='') for _ in range(24)])

def photo(file):
    with Image.open(file) as im:
        im = ImageOps.exif_transpose(im).convert('RGB'); im.thumbnail((1400,1400))
        b=io.BytesIO(); im.save(b,format='JPEG',quality=83,optimize=True)
    return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()

def render(p, demo=False):
    payload=json.dumps(dict(p, colors=THEMES[p['theme']], demo=demo),ensure_ascii=False).replace('<','\\u003c').replace('>','\\u003e').replace('&','\\u0026')
    return Path(__file__).with_name('calendar.html').read_text(encoding='utf-8').replace('__PAYLOAD__',payload)

def validate(p):
    if not isinstance(p,dict) or not isinstance(p.get('days'),list) or len(p['days'])!=24: raise ValueError('El proyecto debe tener 24 días.')
    q=fresh()
    for k in ('title','recipient','subtitle','background','id'):
        if isinstance(p.get(k),str): q[k]=p[k]
    if p.get('theme') in THEMES: q['theme']=p['theme']
    if type(p.get('year')) is int and 2020<=p['year']<=2100: q['year']=p['year']
    for k in ('snow','lock','shuffle'):
        if isinstance(p.get(k),bool): q[k]=p[k]
    for i,d in enumerate(p['days']):
        if not isinstance(d,dict): raise ValueError('Día inválido.')
        for k in ('title','message','link'):
            if isinstance(d.get(k),str): q['days'][i][k]=d[k]
        q['days'][i]['photos']=[x for x in d.get('photos',[]) if isinstance(x,str) and x.startswith('data:image/jpeg;base64,')][:8]
    if not q['background'].startswith('data:image/jpeg;base64,'): q['background']=''
    return q

if 'project' not in st.session_state: st.session_state.project=fresh(); st.session_state.rev=0
p=st.session_state.project
st.markdown('''<style>.stApp{background:linear-gradient(140deg,#faf7f0,#edf5ef)} [data-testid="stSidebar"]{background:#e4eee7} .block-container{padding-top:2rem;max-width:1400px}</style>''',unsafe_allow_html=True)
st.title('🎁 Advent Studio')
st.caption('Crea recuerdos, uno por cada día de diciembre.')
with st.sidebar:
    st.header('Tu proyecto')
    imported=st.file_uploader('Abrir proyecto JSON',type=['json'],key='import')
    if st.button('Importar proyecto',disabled=imported is None):
        try:
            st.session_state.project=validate(json.loads(imported.getvalue())); st.session_state.rev+=1; st.rerun()
        except Exception as e: st.error(f'No se pudo importar: {e}')
    if st.button('Nuevo proyecto'):
        st.session_state.project=fresh(); st.session_state.rev+=1; st.rerun()
    st.info('Guarda el JSON antes de cerrar la sesión. Las fotos están incorporadas en el proyecto.')
r=st.session_state.rev
edit,preview,export=st.tabs(['✏️ Diseñar','🎄 Vista previa','📦 Exportar'])
with edit:
    a,b=st.columns([1,1.35])
    with a:
        st.subheader('Identidad visual')
        for k,label in [('title','Título'),('recipient','Destinatario'),('subtitle','Subtítulo')]:
            p[k]=st.text_input(label,p[k],key=f'{r}_{k}')
        p['year']=st.number_input('Año',2020,2100,p['year'],key=f'{r}_year')
        p['theme']=st.selectbox('Plantilla',list(THEMES),index=list(THEMES).index(p['theme']),key=f'{r}_theme')
        for k,label in [('snow','Nieve animada'),('lock','Bloquear fechas futuras'),('shuffle','Distribución sorpresa')]:
            p[k]=st.checkbox(label,p[k],key=f'{r}_{k}')
        bg=st.file_uploader('Fotografía de fondo opcional',type=['jpg','jpeg','png','webp'],key=f'{r}_bg')
        if st.button('Aplicar fondo',disabled=bg is None):
            try: p['background']=photo(bg)
            except Exception as e: st.error(str(e))
        if p['background']:
            st.image(p['background'],width=180)
            if st.button('Quitar fondo'): p['background']=''; st.rerun()
    with b:
        st.subheader('Las 24 sorpresas')
        completed=sum(bool(d['title'] or d['message'] or d['photos'] or d['link']) for d in p['days'])
        st.progress(completed/24,text=f'{completed} de 24 días personalizados')
        day=st.selectbox('Día de diciembre',range(1,25),format_func=lambda n:f'{n} de diciembre',key=f'{r}_day')
        d=p['days'][day-1]; prefix=f'{r}_{day}'
        d['title']=st.text_input('Título de la sorpresa',d['title'],key=prefix+'_title')
        d['message']=st.text_area('Carta o dedicatoria',d['message'],height=180,key=prefix+'_msg')
        d['link']=st.text_input('Enlace opcional (HTTPS)',d['link'],key=prefix+'_link')
        files=st.file_uploader('Fotografías (hasta 8 por día)',type=['jpg','jpeg','png','webp'],accept_multiple_files=True,key=prefix+'_files')
        if st.button('Agregar fotografías',disabled=not files,key=prefix+'_add'):
            for f in files[:max(0,8-len(d['photos']))]:
                try: d['photos'].append(photo(f))
                except Exception as e: st.error(f'{f.name}: {e}')
        if d['photos']:
            for i,im in enumerate(d['photos']):
                x,y=st.columns([3,1]); x.image(im,width=220)
                if y.button('Eliminar',key=prefix+f'_del{i}'): d['photos'].pop(i); st.rerun()
with preview:
    demo=st.toggle('Modo demostración: abrir todos los días',value=True)
    components.html(render(p,demo),height=1050,scrolling=True)
with export:
    st.subheader('Tu calendario está listo para compartir')
    st.download_button('🎁 Descargar calendario HTML',render(p).encode('utf-8'),'calendario.html','text/html')
    st.download_button('💾 Guardar proyecto editable',json.dumps(p,ensure_ascii=False).encode('utf-8'),'proyecto_adviento.json','application/json')
    st.caption('El HTML incluye las fotos y funciona sin servidor. Para compartir un enlace, publícalo en un alojamiento estático. Los archivos contienen todas las sorpresas, incluso las bloqueadas.')
