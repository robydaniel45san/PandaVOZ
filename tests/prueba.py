"""Pruebas de PandaVoz con voz, traductor e IA simulados. No usan ninguna clave.
Uso:  python tests/prueba.py        (variable CHROME: ruta de otro Chrome o Edge)"""
import json, os, pathlib, re, sys
from playwright.sync_api import sync_playwright
U = (pathlib.Path(__file__).resolve().parent.parent / "index.html").as_uri()
# Navegador simulado: reconocimiento de voz, traductor y audio de la pestaña.
MOCK = """
window.Translator={availability:async()=>'available',create:async o=>({translate:t=>new Promise(r=>setTimeout(()=>r('['+o.targetLanguage+'] '+t),40))})};
window.starts=0;
class R{static async available(o){return o.langs[0]=='en-US'?'available':'unavailable'} static async install(){return true}
 constructor(){this.processLocally=false} start(t){starts++;window._r=this} stop(){this.onend&&this.onend()} abort(){this.stop()}}
window.SpeechRecognition=R;
navigator.mediaDevices.getDisplayMedia=async()=>{const c=new AudioContext(),d=c.createMediaStreamDestination(),o=c.createOscillator(),g=c.createGain();g.gain.value=window.LOUD||.006;o.connect(g).connect(d);o.start();window.gn=g,g.gain.value=window.LOUD??0;return d.stream};
window.res=(...a)=>_r.onresult({resultIndex:0,results:a.map(([t,f])=>{const x=[{transcript:t}];x.isFinal=f;return x})});
window.got={};SpeechRecognition.available=async o=>got[o.langs[0]]?'available':'downloadable';SpeechRecognition.install=async o=>{if(window.deny){deny=false;throw new DOMException('x','NotAllowedError')}got[o.langs[0]]=1;return true};"""
# Transcripción en vivo simulada.
WS="""window.wsLog=[];window.TXT=[];window.WebSocket=class{constructor(u,p){this.u=u;this.p=p;this.k=0;this.readyState=1;window.WS=this;setTimeout(()=>this.onopen(),20)}
 em(o){this.onmessage({data:JSON.stringify(o)})}
 send(s){const m=JSON.parse(s);wsLog.push(m.type);if(m.type=='session.update'){if(window.BADWS&&m.session.audio.input.transcription.delay)this.em({type:'error',error:{message:'delay'}});else setTimeout(()=>this.em({type:'session.updated'}),20)}
  if(m.type=='input_audio_buffer.append'){this.n=(this.n||0)+1;this.pcm=atob(m.audio).length;if(this.n%4==0&&TXT[0]){const w=TXT[0].split(' '),i=(this.n/4-1);if(w[i*3])this.em({type:'conversation.item.input_audio_transcription.delta',item_id:'i'+this.k,delta:w.slice(i*3,i*3+3).join(' ')+' '})}}
  if(m.type=='input_audio_buffer.commit'){const id='i'+this.k++;this.n=0;const t=TXT.shift()||'';setTimeout(()=>{this.em({type:'input_audio_buffer.committed',item_id:id});if(!window.MUTE)setTimeout(()=>this.em({type:'conversation.item.input_audio_transcription.completed',item_id:id,transcript:t}),200)},20)}}
 close(){this.onclose&&this.onclose()}};"""
N=[0,0];chat=[];stt=[];errs=[];FAIL={'c':0};LAG=[0.0]
def ck(n,c,x=''): N[not c]+=1;print('OK   ' if c else 'FALLA',n,'' if c else str(x)[:400])
H={'access-control-allow-origin':'*','access-control-allow-headers':'*'}
def fake(b):
    sysm=b['messages'][0]['content'];u=b['messages'][-1]['content']
    if isinstance(u,list): return 'VEO: Un ejercicio de sumas.\nEN: Can I use AI tools here?\nLEE: Kan ai ius ei-AI tuls jir?\nES: ¿Puedo usar IA?'
    if 'Output only these lines' in sysm:
        last=u.split('LAST:\n')[1];li=u.split('ALREADY LISTED:\n')[1];qs=[x.strip() for x in re.findall(r'[^.?!]*\?',last)]
        return ''.join(f'Q: {x} || ES {x}\n' for x in qs)+f'EN: {last}\nES: NAT {last}\nSUM: tema'
    if 'You translate' in sysm: x=u.split('LAST line:\n')[1];return f'EN: {x}\nES: NAT {x}'
    q=u.split('ANSWER ONLY THIS:\n')[1];return f'EN: I answer {q[:40].strip("? .")}. I use Docker.\nLEE: Ai Án-ser. Ai ius DÓ-ker.\nES: Respondo.\nFALTA: -'
def h(r):
    q=r.request
    if q.method=='OPTIONS': return r.fulfill(status=200,headers=H)
    if 'client_secrets' in q.url: return r.fulfill(status=200,headers={**H,'content-type':'application/json'},body='{"value":"ek_test"}')
    if 'transcriptions' in q.url: stt.append(1);return r.fulfill(status=200,headers={**H,'content-type':'application/json'},body=json.dumps({'text':'What about backup voice?' if len(q.post_data_buffer)>60000 else ''}))
    b=json.loads(q.post_data);chat.append(b)
    if FAIL['c']: return r.fulfill(status=500,headers=H,body='x')
    a=fake(b);k=len(a)//2
    r.fulfill(status=200,headers={**H,'content-type':'text/event-stream'},body=''.join('data: '+json.dumps({'choices':[{'delta':{'content':x}}]})+'\n\n' for x in (a[:k],a[k:]))+'data: [DONE]\n\n')
p=sync_playwright().start();b=p.chromium.launch(executable_path=os.environ.get('CHROME') or None,args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
B=MOCK+WS
def page(x=''):
    cx=b.new_context(viewport={'width':1512,'height':860});cx.route('https://api.openai.com/**',h);cx.route('https://fonts.g*/**',lambda r:r.abort());g=cx.new_page();g.on('pageerror',lambda e:errs.append(str(e)));g.add_init_script(B+x);g.goto(U);g.wait_for_timeout(500);return g

# ---------- pruebas
pg=page();w=pg.wait_for_timeout;t=lambda q:pg.inner_text(q)
com=True
pg.evaluate("$('aiSet').open=true");pg.fill('#aiKey','sk-abc');pg.click('#aiTest');w(700);ck('Probar IA','funciona' in t('#aiMsg') or 'funciona' in pg.evaluate("$('aiMsg').textContent"),pg.evaluate("$('aiMsg').textContent"))
def start(g):
    g.click('#bCall')
    if com: g.click('#askYes')
    g.wait_for_timeout(700)
start(pg);ck('voz en vivo conectada',pg.evaluate('liveOn()'),pg.evaluate('[wsLog,diagErr]'));ck('usa clave temporal',pg.evaluate('WS.p[1]').endswith('ek_test'))
def say(g,x,ms=3200):
    g.evaluate("x=>{TXT.push(x);gn.gain.value=.2}",x);g.wait_for_timeout(ms//2);mid=g.evaluate("$('draft').textContent");g.wait_for_timeout(ms-ms//2);g.evaluate('gn.gain.value=0');g.wait_for_timeout(1500);return mid
m=say(pg,'We work with clients in the United States and we write tests first. Can you tell me about one project? And why do you want to join our team?')
ck('traduce mientras habla',len(m)>5,m);ck('dos preguntas, dos tarjetas',pg.evaluate('cards.length')==2,pg.evaluate('cards.map(c=>c.q)'));ck('muestra la primera','1.' in t('#answer h3'),t('#answer'))
ck('la segunda espera lista','2.' in t('#queue') and 'lista' in t('#queue'),t('#queue'));ck('frases emparejadas',pg.locator('#answer .pair').count()==2);a=t('#answer .say')
say(pg,'And also what salary do you expect?');ck('no cambia la respuesta en pantalla',t('#answer .say')==a,t('#answer .say'));ck('tercera en cola',pg.evaluate('cards.length')==3)
ck('no usa la voz lenta',len(stt)<=1,len(stt));ck('audio 24k PCM',pg.evaluate('WS.pcm')==6144,pg.evaluate('WS.pcm'))
pg.click('#bNext');w(200);ck('siguiente','2.' in t('#answer h3') and 'Empieza con' in t('#answer'),t('#answer'));
pg.click('#bFloat');w(500);P=lambda e:pg.evaluate("e=>pip.document.getElementById(e).textContent",e);ck('flotante',('Docker' in P('s')) and 'espera' in P('pq') and P('nx')=='Ya respondí, siguiente',(P('s'),P('pq'),P('nx')))
ck('flotante: lectura debajo',pg.evaluate("[...pip.document.querySelectorAll('.pair')].every(p=>{const a=p.querySelector('.say').getBoundingClientRect(),b=p.querySelector('.read').getBoundingClientRect();return b.top>=a.bottom-1&&Math.abs(a.left-b.left)<2})"));pg.evaluate("pip.document.getElementById('nx').click()");w(200);ck('siguiente desde flotante','3.' in t('#answer h3'));pg.evaluate("pip.document.getElementById('nx').click()");w(150);ck('todo respondido','Ya la respondiste' in t('#oldNote'),t('#oldNote'))
w(5500);say(pg,'Where do you live now?');ck('nueva pregunta se muestra sola','4.' in t('#answer h3'),t('#answer h3'));ck('sin puente en turno nuevo','Empieza' not in t('#answer'))
say(pg,'Where do you live now?');ck('repetida no duplica',pg.evaluate('cards.length')==4)
w(13500);say(pg,'What is a transaction in a database?');ck('pasa sola tras tu turno','5.' in t('#answer h3'),(t('#answer h3'),pg.evaluate('turn')))
pg.evaluate("lock=Date.now()+2500;put({say:'MI IDEA'});$('len').value='corta'");w(100)
say(pg,'Thanks for that.',1500);pg.click('#bAsk');w(700);ck('Responder ahora','lo último' in t('#answer h3'),t('#answer h3'))
pg.evaluate("()=>{const c=document.createElement('canvas');c.width=1280;c.height=720;const x=c.getContext('2d');setInterval(()=>{x.fillStyle='#'+(Math.random()*4095|0).toString(16).padStart(3,'0');x.fillRect(0,0,1280,720)},100);const v=c.captureStream(10).getVideoTracks()[0];stream.getVideoTracks=()=>[v]}");w(300);pg.click('#bScreen');w(2500);ck('lee pantalla','ejercicio' in t('#answer').lower() and isinstance(chat[-1]['messages'][-1]['content'],list),(t('#answer'),t('#status')))
pg.evaluate("window.MUTE=1");n=len(stt);say(pg,'x',2500);w(5500);ck('si la voz en vivo falla, respaldo',len(stt)>n and any('backup' in c for c in pg.evaluate('cards.map(c=>c.q)')),pg.evaluate('cards.map(c=>c.q)'));pg.evaluate("window.MUTE=0")
pg.evaluate("WS.close()");w(2500);ck('reconecta',pg.evaluate('liveOn()'))
FAIL['c']=1;w(200);say(pg,'How do you handle errors in production?');w(500);ck('IA caída: da algo',pg.evaluate("cards.at(-1).raw").startswith('EN:'),pg.evaluate('cards.at(-1)'));FAIL['c']=0
ck('transcripción completa en registro',pg.evaluate("reg.map(r=>r.en).join(' ')").count('?')>=5);w(5500);say(pg,"I'm so sorry, but I'm not able to understand you.");ck('modo chat solo',pg.evaluate('chat') and pg.locator('#answer .paste').count()==1 and 'chat' in t('#answer h3'),t('#answer'))
c0=len(chat);say(pg,'What is your native language?');ck('chat: respuesta escrita',any('paste it in the chat' in str(x['messages'][0]['content']) for x in chat[c0:]));pg.click('#bChat');ck('chat se apaga',not pg.evaluate('chat'))
R=pg.evaluate("""["Do you understand me?","Tell me if you don't understand","I understand.","Users don't understand the menu","I can't follow you","I cannot quite understand, sorry"].map(x=>{lostT=0;chat=false;lost(x);return chat})""");ck('distingue frases',R==[False]*4+[True]*2,R)
pg.evaluate("setChat(false)");pg.click('#bStop');w(200);ck('Detener',pg.evaluate('!active&&!live'))
pg.click('#bWipe');pg.click('#bWipe');w(100);ck('borrar',pg.evaluate('reg.length+cards.length')==0)
pg.evaluate('pick(3)');ck('tarjetas',pg.locator('#answer .pair').count()>0);pg.evaluate("localLang=localLang||'en-US'");pg.locator('.tools button').nth(1).click();w(100);pg.evaluate("rec&&(rec.onresult?res(['hello',true]):0)");w(100);pg.evaluate("rec&&rec.onend&&rec.onend()");ck('palabras difíciles',pg.locator('#hard button').count()>0)
ck('sin errores JS',not errs,errs)
g=page('window.BADWS=1;');g.evaluate("$('aiSet').open=true");g.fill('#aiKey','sk-abc');g.click('#aiTest');g.wait_for_timeout(700);start(g);ck('sesión simple si rechaza opciones',g.evaluate('liveOn()'),g.evaluate('diagErr'))
g=page();g.click('#bPrep');g.wait_for_timeout(500);start(g);g.evaluate("res(['how would you fix a slow query',true])");g.wait_for_timeout(1500);ck('sin clave: tarjeta',g.locator('#answer h2').count()==1,g.inner_text('#answer'))
g.set_viewport_size({'width':390,'height':800});ck('sin desborde móvil',g.evaluate('document.documentElement.scrollWidth')<=390,g.evaluate('document.documentElement.scrollWidth'))
g=page();E=pathlib.Path(__file__).resolve().parent.parent/'ejemplos';I=lambda:g.evaluate("$('ctxInfo').textContent")
g.set_input_files('#ctxFile',str(E/'plantilla-contexto.txt'));g.wait_for_timeout(200);ck('contexto: la plantilla cuenta como vacía',I().startswith('Contexto vacío'),I())
g.set_input_files('#ctxFile',str(E/'contexto-ejemplo.txt'));g.wait_for_timeout(200);ck('contexto: carga el ejemplo',I().startswith('Contexto listo') and 'Me llamo Ana' in g.evaluate('RULES()'),I())
g.reload();g.wait_for_timeout(400);ck('contexto: se recuerda',g.evaluate("$('ctxPill').textContent").endswith('✓'))
ck('sin errores JS 2',not errs,errs);print(N[0],'bien,',N[1],'mal');b.close();p.stop()
sys.exit(1 if N[1] else 0)
