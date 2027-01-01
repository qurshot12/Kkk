"""tools/konusma-carki.html dosyasını /cark adresine yükler. Sitedeki diğer dosyalar (quiz) aynen kalır.
Netlify anahtarı burada yok, ortamın kayıtlı gizli anahtarından gelir."""
import hashlib, json, pathlib, time, urllib.request
B = 'https://api.netlify.com/api/v1/'
SITE = '16eb946d-0b1f-4f57-b120-68db2969d258'
def call(m, u, d=None, ct='application/json'):
    return json.load(urllib.request.urlopen(urllib.request.Request(B + u, data=d, method=m, headers={'Content-Type': ct})))
cur = {f['path']: f['sha'] for f in call('GET', f'sites/{SITE}/files')}
assert '/index.html' in cur
b = (pathlib.Path(__file__).parent / 'konusma-carki.html').read_bytes()
h = hashlib.sha1(b).hexdigest()
d = call('POST', f'sites/{SITE}/deploys', json.dumps({'files': {**cur, '/cark/index.html': h}}).encode())
if h in d['required']:
    call('PUT', f"deploys/{d['id']}/files/cark/index.html", b, 'application/octet-stream')
for _ in range(20):
    x = call('GET', 'deploys/' + d['id'])
    if x['state'] in ('ready', 'error'):
        break
    time.sleep(1.5)
print(x['state'], [(f['path'], f['sha'][:8]) for f in call('GET', f'sites/{SITE}/files')], h[:8])
