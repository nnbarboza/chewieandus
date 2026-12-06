/* ============================================================
   Chewie&Us — backend (Google Apps Script)
   Se pega entero en Extensiones › Apps Script del Sheet «Chewie&Us».

   Primera vez: ejecutar setup() (crea pestañas/columnas, guarda el ID del Sheet).
   Luego: Implementar › Nueva implementación › Aplicación web
          Ejecutar como: yo · Acceso: cualquier usuario → copiar la URL /exec.
   Cada cambio en handlers: Gestionar implementaciones › ✏️ › Versión nueva.
   ============================================================ */
const VERSION = '0.1.0';
const PAGES_URL = 'https://nnbarboza.github.io/chewieandus/';

const HEADERS = {
  Usuarios:  ['username', 'nombre', 'avatar', 'color', 'activo', 'pin', 'curso', 'clase'],
  Lecciones: ['id', 'ts', 'username', 'unidad', 'leccion', 'estrellas', 'aciertos', 'total', 'pipas'],
  Estado:    ['username', 'ts', 'json'],
  Invitados: ['username', 'nombre', 'avatar', 'creado', 'ultimo'],
  Config:    ['clave', 'valor', 'nota']
};

function _ss() {
  const id = PropertiesService.getScriptProperties().getProperty('SHEET_ID');
  return id ? SpreadsheetApp.openById(id) : SpreadsheetApp.getActiveSpreadsheet();
}
function _json(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
function _cell(v) { return v instanceof Date ? Utilities.formatDate(v, Session.getScriptTimeZone(), "yyyy-MM-dd'T'HH:mm:ss") : v; }
function _readSheet(name) {
  const sh = _ss().getSheetByName(name);
  if (!sh || sh.getLastRow() < 2) return [];
  const vals = sh.getDataRange().getValues(), head = vals[0].map(h => String(h).trim());
  return vals.slice(1).filter(r => r.some(c => c !== '' && c !== null))
    .map(r => { const o = {}; head.forEach((h, i) => { if (h) o[h] = _cell(r[i]); }); return o; });
}
function _append(name, obj) {
  const sh = _ss().getSheetByName(name);
  const head = sh.getRange(1, 1, 1, sh.getLastColumn()).getValues()[0].map(h => String(h).trim());
  sh.appendRow(head.map(h => (obj[h] === undefined || obj[h] === null) ? '' : obj[h]));
}
function _payload(p) { return p.payload ? (typeof p.payload === 'string' ? JSON.parse(p.payload) : p.payload) : p; }
const _u = v => String(v == null ? '' : v).trim().toLowerCase();

/* ---------- puerta de entrada ---------- */
function doGet(e) { return _despachar((e && e.parameter) || {}); }
const HANDLERS = {
  ping:         () => _json({ ok: true, data: { version: VERSION } }),
  getBootstrap: handleGetBootstrap,
  login:        handleLogin,
  cambiarPin:   handleCambiarPin,
  cambiarColor: handleCambiarColor,
  saveInvitado: handleSaveInvitado,
  saveLeccion:  handleSaveLeccion,
  saveEstado:   handleSaveEstado
};
function _despachar(p) {
  const h = HANDLERS[p.action];
  if (!h) return _json({ ok: false, error: 'Acción desconocida: ' + p.action });
  try { return h(p); } catch (err) { return _json({ ok: false, error: String(err && err.message || err) }); }
}

function setup() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  PropertiesService.getScriptProperties().setProperty('SHEET_ID', ss.getId());
  Object.keys(HEADERS).forEach(name => {
    const sh = ss.getSheetByName(name) || ss.insertSheet(name);
    const actual = sh.getLastColumn() ? sh.getRange(1, 1, 1, sh.getLastColumn()).getValues()[0].map(String) : [];
    const faltan = HEADERS[name].filter(c => actual.indexOf(c) < 0);
    if (faltan.length) sh.getRange(1, actual.filter(String).length + 1, 1, faltan.length).setValues([faltan]);
    sh.setFrozenRows(1); sh.getRange(1, 1, 1, sh.getLastColumn()).setFontWeight('bold');
  });
  // El json del estado puede ser largo: columna ancha y sin ajuste.
  const est = ss.getSheetByName('Estado'); est.setColumnWidth(3, 400);
  Logger.log('✅ Listo. Pestañas: ' + Object.keys(HEADERS).join(', '));
}

/* ---------- usuarios ---------- */
function _pin(v) { const s = String(v == null ? '' : v).trim(); return /^\d{1,4}$/.test(s) ? s.padStart(4, '0') : s; }
function handleLogin(d) {
  const u = _readSheet('Usuarios').find(x => _u(x.username) === _u(d.username));
  if (!u) return _json({ ok: false, error: 'No existe ese usuario' });
  const pin = _pin(u.pin);
  if (pin && pin !== _pin(d.pin)) return _json({ ok: false, error: 'PIN incorrecto' });
  return _json({ ok: true, data: { username: u.username } });
}
function handleCambiarPin(d) {
  const nuevo = String(d.nuevo || '').trim();
  if (!/^\d{4}$/.test(nuevo)) return _json({ ok: false, error: 'El PIN tiene que tener 4 números' });
  const sh = _ss().getSheetByName('Usuarios'), vals = sh.getDataRange().getValues(), H = vals[0].map(String);
  const iU = H.indexOf('username'), iP = H.indexOf('pin');
  const r = vals.findIndex((v, k) => k > 0 && _u(v[iU]) === _u(d.username));
  if (r < 0 || iP < 0) return _json({ ok: false, error: 'No existe ese usuario' });
  const actual = _pin(vals[r][iP]);
  if (actual && actual !== _pin(d.pin)) return _json({ ok: false, error: 'PIN incorrecto' });
  sh.getRange(r + 1, iP + 1).setNumberFormat('@').setValue(nuevo);
  return _json({ ok: true, data: { username: vals[r][iU] } });
}
function handleCambiarColor(p) {
  const d = _payload(p);
  const PALETA = ['#F6C445', '#F4A7B9', '#C9A7EB', '#9CCBE8', '#A8D8B0', '#B9D98B', '#F6A96B', '#FFFDF8'];
  const color = String(d.color || '').toUpperCase();
  if (PALETA.indexOf(color) < 0) return _json({ ok: false, error: 'Color no permitido' });
  const sh = _ss().getSheetByName('Usuarios'), vals = sh.getDataRange().getValues(), H = vals[0].map(String);
  const iU = H.indexOf('username'), iC = H.indexOf('color');
  const r = vals.findIndex((v, k) => k > 0 && _u(v[iU]) === _u(d.username));
  if (r < 0 || iC < 0) return _json({ ok: false, error: 'No existe ese usuario' });
  sh.getRange(r + 1, iC + 1).setValue(color);
  return _json({ ok: true, data: { color: color } });
}
function handleSaveInvitado(p) {
  const d = _payload(p), u = String(d.username || '').trim();
  if (!u) return _json({ ok: false, error: 'Falta el invitado' });
  const ts = d.ts || new Date().toISOString();
  const sh = _ss().getSheetByName('Invitados'), vals = sh.getDataRange().getValues(), H = vals[0].map(String);
  for (let r = 1; r < vals.length; r++) {
    if (String(vals[r][H.indexOf('username')]) === u) { sh.getRange(r + 1, H.indexOf('ultimo') + 1).setValue(ts); return _json({ ok: true, data: { username: u } }); }
  }
  _append('Invitados', { username: u, nombre: d.nombre || '', avatar: d.avatar || '', creado: ts, ultimo: ts });
  return _json({ ok: true, data: { username: u } });
}

/* ---------- progreso ---------- */
function handleGetBootstrap() {
  return _json({ ok: true, data: {
    version:  VERSION,
    config:   _readSheet('Config'),
    usuarios: _readSheet('Usuarios').map(u => { const r = Object.assign({}, u); r.tienePin = String(u.pin || '').trim() !== ''; delete r.pin; return r; }),
    estados:  _readSheet('Estado')
  } });
}
/** Una fila por lección terminada (idempotente por id: los reintentos del móvil no duplican). */
function handleSaveLeccion(p) {
  const d = _payload(p);
  if (!d.id || !d.username) return _json({ ok: false, error: 'Faltan datos' });
  const lock = LockService.getScriptLock(); lock.waitLock(10000);
  try {
    if (!_readSheet('Lecciones').some(r => String(r.id) === String(d.id)))
      _append('Lecciones', { id: d.id, ts: d.ts || new Date().toISOString(), username: _u(d.username), unidad: d.unidad || '', leccion: d.leccion || '',
        estrellas: Number(d.estrellas) || 0, aciertos: Number(d.aciertos) || 0, total: Number(d.total) || 0, pipas: Number(d.pipas) || 0 });
  } finally { lock.releaseLock(); }
  return _json({ ok: true, data: { id: d.id } });
}
/** Una fila por usuario con todo su progreso (JSON). Solo se pisa con un estado más reciente. */
function handleSaveEstado(p) {
  const d = _payload(p), u = _u(d.username);
  if (!u || !d.json) return _json({ ok: false, error: 'Faltan datos' });
  const lock = LockService.getScriptLock(); lock.waitLock(10000);
  try {
    const sh = _ss().getSheetByName('Estado'), vals = sh.getDataRange().getValues(), H = vals[0].map(String);
    const iU = H.indexOf('username'), iT = H.indexOf('ts'), iJ = H.indexOf('json');
    const r = vals.findIndex((v, k) => k > 0 && _u(v[iU]) === u);
    if (r < 0) _append('Estado', { username: u, ts: d.ts, json: d.json });
    else if (String(d.ts || '') >= String(_cell(vals[r][iT]) || '')) {
      sh.getRange(r + 1, iT + 1).setNumberFormat('@').setValue(d.ts);
      sh.getRange(r + 1, iJ + 1).setValue(d.json);
    }
  } finally { lock.releaseLock(); }
  return _json({ ok: true, data: { username: u } });
}

/* ============================================================
   VOCES (Google Cloud Text-to-Speech) — se generan una vez y van al repo como MP3.
   Script Properties: TTS_KEY (la misma clave de AventurApp). Sin permisos extra: solo voces clásicas.
   ============================================================ */
/* Voz elegida: Autonoe. Chewie a ritmo normal; palabras y respuestas algo más lentas para que se entiendan. */
const VOZ = {
  chewie: { name: 'en-GB-Chirp3-HD-Autonoe', speakingRate: 1 },
  nativa: { name: 'en-GB-Chirp3-HD-Autonoe', speakingRate: 0.88 }
};

function _tts(texto, voz) {
  const props = PropertiesService.getScriptProperties(), key = props.getProperty('TTS_KEY');
  const oauth = !!voz.model, proyecto = props.getProperty('GCP_PROJECT') || '';
  if (!oauth && !key) throw new Error('Falta TTS_KEY en Propiedades del script.');
  const audioConfig = { audioEncoding: 'MP3', speakingRate: voz.speakingRate || 1 };
  const input = { text: texto }; if (voz.prompt) input.prompt = voz.prompt;
  const voice = { languageCode: voz.languageCode || voz.name.split('-').slice(0, 2).join('-'), name: voz.name }; if (voz.model) voice.modelName = voz.model;
  const r = UrlFetchApp.fetch('https://texttospeech.googleapis.com/v1/text:synthesize' + (oauth ? '' : '?key=' + encodeURIComponent(key)), {
    method: 'post', contentType: 'application/json', muteHttpExceptions: true,
    headers: oauth ? { Authorization: 'Bearer ' + ScriptApp.getOAuthToken(), 'x-goog-user-project': proyecto } : {},
    payload: JSON.stringify({ input: input, voice: voice, audioConfig: audioConfig }) });
  const j = JSON.parse(r.getContentText());
  if (!j.audioContent) throw new Error('Google TTS: ' + r.getContentText().slice(0, 300));
  return Utilities.base64Decode(j.audioContent);
}
function _carpeta(nombre, padre) {
  const it = padre ? padre.getFoldersByName(nombre) : DriveApp.getFoldersByName(nombre);
  return it.hasNext() ? it.next() : (padre ? padre.createFolder(nombre) : DriveApp.createFolder(nombre));
}

/** 1) Una muestra por cada voz británica (Chirp3-HD, Studio, Neural2) en Drive › Chewie&Us voces › pruebas. */
function probarVoces() {
  const key = PropertiesService.getScriptProperties().getProperty('TTS_KEY');
  if (!key) throw new Error('Falta TTS_KEY en Propiedades del script.');
  const f = _carpeta('pruebas ' + Utilities.formatDate(new Date(), 'Europe/Madrid', 'dd-MM HH.mm'), _carpeta('Chewie&Us voces'));
  const r = JSON.parse(UrlFetchApp.fetch('https://texttospeech.googleapis.com/v1/voices?languageCode=en-GB&key=' + encodeURIComponent(key), { muteHttpExceptions: true }).getContentText());
  if (!r.voices) throw new Error(JSON.stringify(r).slice(0, 300));
  let n = 0;
  r.voices.map(v => v.name).filter(x => /^en-GB-(Chirp3-HD|Studio|Neural2)/.test(x)).sort().slice(0, 40).forEach(name => {
    try { f.createFile(Utilities.newBlob(_tts("Hi! I'm Chewie! Today it's Tuesday and it's sunny. You mustn't wash a hamster with water!", { name: name, speakingRate: 0.95 }), 'audio/mpeg', name.replace('en-GB-', '') + '.mp3')); n++; }
    catch (e) { Logger.log('✗ ' + name + ': ' + e.message); }
  });
  Logger.log('✅ ' + n + ' muestras: ' + f.getUrl());
}

/** 2) Genera SOLO los MP3 que faltan en el repo (lista: audio/faltan.json en GitHub Pages).
    Los deja en Drive › Chewie&Us voces › Nuevos AAAA-MM-DD › audio › u01/, ui/, casa/…
    Descargá esa carpeta «Nuevos…» y dejala en CHEWIEANDUS del Escritorio. Si se corta por tiempo, ejecútalo otra vez (sigue en la misma carpeta). */
function generarAudios() {
  const t0 = Date.now(), hoy = Utilities.formatDate(new Date(), 'Europe/Madrid', 'yyyy-MM-dd');
  const lote = _carpeta('Nuevos ' + hoy, _carpeta('Chewie&Us voces')), raiz = _carpeta('audio', lote);
  const lista = JSON.parse(UrlFetchApp.fetch(PAGES_URL + 'audio/faltan.json?t=' + Date.now()).getContentText());
  if (!lista.length) { Logger.log('✅ No falta ningún audio.'); return; }
  const dirs = {}, hay = {};
  const dir = sub => {
    if (!dirs[sub]) { dirs[sub] = _carpeta(sub, raiz); hay[sub] = {}; const it = dirs[sub].getFiles(); while (it.hasNext()) hay[sub][it.next().getName()] = true; }
    return dirs[sub];
  };
  let n = 0, faltan = 0;
  for (const a of lista) {
    const [sub, file] = a.file.split('/'), d = dir(sub);
    if (hay[sub][file]) continue;
    if (Date.now() - t0 > 300000) { faltan++; continue; }
    try { d.createFile(Utilities.newBlob(_tts(a.text, VOZ[a.voz] || VOZ.nativa), 'audio/mpeg', file)); hay[sub][file] = true; n++; }
    catch (e) { Logger.log('✗ ' + a.file + ': ' + e.message); faltan++; }
  }
  Logger.log((faltan ? '⏳ Faltan ' + faltan + ', ejecútalo otra vez. ' : '✅ Listo: descargá la carpeta «Nuevos ' + hoy + '». ') + 'Hechos ahora: ' + n + '. ' + lote.getUrl());
}
