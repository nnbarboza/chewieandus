# Genera audio/textos.json: la lista de todos los MP3 que la app espera (archivo, texto, voz).
# Code.gs › generarAudios() lo lee desde GitHub Pages y crea los MP3 en Drive.
import json, glob, os
out = []
C = json.load(open('content/comun.json'))
for k, v in C['ui'].items(): out.append(dict(file='ui/%s.mp3' % k, text=v['en'], voz='chewie'))
for it in C['casa']: out.append(dict(file='casa/%s.mp3' % it['id'], text=it['en'], voz='nativa'))
for f in sorted(glob.glob('content/*/u*.json')):
    U = json.load(open(f))
    for k, v in U['dic'].items():
        out.append(dict(file='%s/%s.mp3' % (U['id'], k), text=v['en'], voz=v.get('voz', 'nativa')))
os.makedirs('audio', exist_ok=True)
json.dump(out, open('audio/textos.json', 'w'), ensure_ascii=False, indent=0)
faltan = [a for a in out if not os.path.exists('audio/' + a['file'])]
json.dump(faltan, open('audio/faltan.json', 'w'), ensure_ascii=False, indent=0)  # generarAudios() solo hace estos
print(len(out), 'audios ·', len(faltan), 'faltan')
