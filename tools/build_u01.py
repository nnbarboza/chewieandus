# Genera content/pampaul/u01.json (fuente del contenido de la unidad 1).
# Editar aquí y ejecutar: python3 tools/build_u01.py && python3 tools/build_textos.py
import json, os
D = {}
def e(id, en, es, img='', txt=False, voz=None):
    D[id] = {k: v for k, v in dict(en=en, es=es, img=img, txt=txt or None, voz=voz).items() if v}

# L1 About me
e('hello', 'Hello!', '¡Hola!', '👋')
e('name_q', "What's your name?", '¿Cómo te llamas?', voz='chewie')
e('name_a', "My name's Chewie.", 'Me llamo Chewie.')
e('meet', 'Nice to meet you!', '¡Encantado de conocerte!', '🤝')
e('age_q', 'How old are you?', '¿Cuántos años tienes?', voz='chewie')
e('age_a', "I'm eight months old.", 'Tengo ocho meses.')
e('from_q', 'Where do you come from?', '¿De dónde eres?', voz='chewie')
e('from_a', "I'm a Syrian hamster. My family comes from Syria!", 'Soy un hámster sirio. ¡Mi familia viene de Siria!')
NUM = ['one','two','three','four','five','six','seven','eight','nine','ten','eleven','twelve']
NUM_ES = ['uno','dos','tres','cuatro','cinco','seis','siete','ocho','nueve','diez','once','doce']
for i, (n, s) in enumerate(zip(NUM, NUM_ES), 1):
    e('n%d' % i, n, s, str(i), txt=True)

# L2 Days
DAYS = [('mon','Monday','lunes'),('tue','Tuesday','martes'),('wed','Wednesday','miércoles'),('thu','Thursday','jueves'),
        ('fri','Friday','viernes'),('sat','Saturday','sábado'),('sun','Sunday','domingo')]
for k, en, es in DAYS:
    e('d_' + k, en, es, en[:3], txt=True)
e('today_q', 'What day is it today?', '¿Qué día es hoy?', voz='chewie')
e('today_tue', "Today it's Tuesday.", 'Hoy es martes.')
e('today_fri', "Today it's Friday.", 'Hoy es viernes.')
e('today_sun', "Today it's Sunday.", 'Hoy es domingo.')
e('after_wed', 'What day comes after Wednesday?', '¿Qué día viene después del miércoles?', voz='chewie')
e('after_sat', 'What day comes after Saturday?', '¿Qué día viene después del sábado?', voz='chewie')
e('weekend', 'Saturday and Sunday are the weekend!', '¡El sábado y el domingo son el fin de semana!', '🎉')

# L3 Weather + clothes
for k, en, es, im in [('sunny',"It's sunny.",'Hace sol.','☀️'),('rainy',"It's rainy.",'Está lloviendo.','🌧️'),
    ('windy',"It's windy.",'Hace viento.','🌬️'),('snowy',"It's snowy.",'Está nevando.','❄️'),
    ('cloudy',"It's cloudy.",'Está nublado.','☁️'),('hot',"It's hot.",'Hace calor.','🥵'),('cold',"It's cold.",'Hace frío.','🥶')]:
    e('w_' + k, en, es, im)
e('weather_q', "What's the weather like today?", '¿Qué tiempo hace hoy?', voz='chewie')
for k, en, es, im in [('sunglasses','sunglasses','gafas de sol','🕶️'),('scarf','a scarf','una bufanda','🧣'),
    ('umbrella','an umbrella','un paraguas','☂️'),('jacket','a jacket','una chaqueta','🧥'),('boots','boots','botas','👢')]:
    e('c_' + k, en, es, im)
e('need_rain', "It's rainy. What do you need?", 'Está lloviendo. ¿Qué necesitas?', '🌧️', voz='chewie')
e('need_cold', "It's cold and snowy. What do you need?", 'Hace frío y nieva. ¿Qué necesitas?', '❄️', voz='chewie')
e('need_sun', "It's sunny and hot. What do you need?", 'Hace sol y calor. ¿Qué necesitas?', '☀️', voz='chewie')
e('put_scarf', "It's cold. I'm putting on my scarf.", 'Hace frío. Me pongo la bufanda.', '🧣')

# L4 Looking after Chewie: must / mustn't
for k, en, es, im in [('feed','feed Chewie','dar de comer a Chewie','🌻'),('water','give him water','darle agua','💧'),
    ('clean','clean his cage','limpiar su jaula','🧹'),('play','play with him','jugar con él','🎾'),
    ('sand','give him a sand bath','darle un baño de arena','🏖️'),('gentle','be gentle','tener cuidado','🤲')]:
    e('ch_' + k, en, es, im)
e('m_feed', 'You must feed Chewie every day.', 'Tienes que darle de comer a Chewie cada día.', '🌻')
e('m_water', 'You must give him fresh water.', 'Tienes que darle agua fresca.', '💧')
e('m_clean', 'You must clean his cage every week.', 'Tienes que limpiar su jaula cada semana.', '🧹')
e('mn_wash', "You mustn't wash a hamster with water!", '¡No puedes lavar a un hámster con agua!', '🚿')
e('mn_wake', "You mustn't wake him up in the day. Hamsters sleep in the day!", 'No debes despertarlo de día. ¡Los hámsters duermen de día!', '😴')
e('mn_squeeze', "You mustn't squeeze him.", 'No debes apretarlo.', '✊')
e('why_feed', 'Why do you have to feed Chewie?', '¿Por qué tienes que darle de comer a Chewie?', '🌻', voz='chewie')
e('why_water', 'Why do you have to give him water?', '¿Por qué tienes que darle agua?', '💧', voz='chewie')
e('b_hungry', "Because he's hungry.", 'Porque tiene hambre.', '😋')
e('b_thirsty', "Because he's thirsty.", 'Porque tiene sed.', '🥤')
e('b_tired', "Because he's tired.", 'Porque está cansado.', '🥱')
e('we_feed', 'We must feed Chewie.', 'Tenemos que dar de comer a Chewie.')

# L5 Free time
for k, en, es, im in [('read',"I'm reading.",'Estoy leyendo.','📖'),('draw',"I'm drawing.",'Estoy dibujando.','🎨'),
    ('game',"I'm playing a video game.",'Estoy jugando a un videojuego.','🎮'),('music',"I'm listening to music.",'Estoy escuchando música.','🎧'),
    ('tv',"I'm watching TV.",'Estoy viendo la tele.','📺'),('phone',"I'm talking on the phone.",'Estoy hablando por teléfono.','📞')]:
    e('a_' + k, en, es, im)
e('doing_q', 'What are you doing?', '¿Qué estás haciendo?', voz='chewie')
e('chewie_q', 'What is Chewie doing?', '¿Qué está haciendo Chewie?', voz='chewie')
e('h_wheel', "He's running on his wheel.", 'Está corriendo en su rueda.', '🛞')
e('h_sleep', "He's sleeping.", 'Está durmiendo.', '😴')
e('h_eat', "He's eating seeds.", 'Está comiendo pipas.', '🌻')
e('chore', 'Chore', 'Tarea de casa', '🧹')
e('fun', 'Fun', 'Diversión', '🎉')
e('x_bed', 'make your bed', 'hacer la cama', '🛏️')
e('x_rubbish', 'take out the rubbish', 'sacar la basura', '🗑️')
e('x_game', 'play a video game', 'jugar a un videojuego', '🎮')
e('x_draw', 'draw a picture', 'hacer un dibujo', '🎨')

# L6 Story
STORY = [
  ('s1', "On Monday it's sunny. I'm running on my wheel!", 'El lunes hace sol. ¡Estoy corriendo en mi rueda!', '☀️🐹🛞'),
  ('s2', "On Tuesday it's rainy. Gina is reading a book.", 'El martes llueve. Gina está leyendo un libro.', '🌧️👧📖'),
  ('s3', "On Wednesday it's windy. Gina must clean my cage.", 'El miércoles hace viento. Gina tiene que limpiar mi jaula.', '🌬️🧹🏠'),
  ('s4', "On Thursday it's cold. I'm sleeping in my little house.", 'El jueves hace frío. Estoy durmiendo en mi casita.', '🥶😴🏠'),
  ('s5', "On Friday it's snowy! Gina is putting on her scarf.", '¡El viernes nieva! Gina se está poniendo la bufanda.', '❄️👧🧣'),
  ('s6', "On Saturday it's hot. I'm drinking water. I'm thirsty!", 'El sábado hace calor. Estoy bebiendo agua. ¡Tengo sed!', '🥵🐹💧'),
  ('s7', "On Sunday… surprise! Gina gives me sunflower seeds. Yummy!", 'El domingo… ¡sorpresa! Gina me da pipas. ¡Qué ricas!', '🎁🌻😋'),
]
for k, en, es, im in STORY:
    e(k, en, es, im, voz='chewie')
e('sq_wed', "What's the weather like on Wednesday?", '¿Qué tiempo hace el miércoles?', voz='chewie')
e('sq_mon', 'What is Chewie doing on Monday?', '¿Qué hace Chewie el lunes?', voz='chewie')
e('sq_sat', 'Why is Chewie drinking water?', '¿Por qué bebe agua Chewie?', voz='chewie')
e('sq_sun', 'What does Chewie get on Sunday?', '¿Qué le dan a Chewie el domingo?', voz='chewie')
e('seeds', 'Sunflower seeds', 'Pipas de girasol', '🌻')
e('book', 'A book', 'Un libro', '📖')
e('s_reading', "He's reading.", 'Está leyendo.', '📖')

def esc(o, ok, q=None, img=None, cal=None):
    p = dict(t='escucha', id=ok, op=o)
    return p
L = [
 dict(id='l1', titulo='Hello, Chewie!', emoji='👋', pasos=[
   dict(t='aprende', ids=['hello','name_q','name_a','meet']),
   dict(t='pregunta', q='name_q', op=['name_a','age_a','meet'], ok='name_a'),
   dict(t='frase', id='name_a', extra=['your','is']),
   dict(t='aprende', ids=['age_q','age_a','from_q','from_a']),
   dict(t='pregunta', q='age_q', op=['age_a','name_a','hello'], ok='age_a'),
   dict(t='pregunta', q='from_q', op=['from_a','age_a','meet'], ok='from_a'),
   dict(t='aprende', ids=['n%d' % i for i in range(1, 13)]),
   dict(t='escucha', id='n8', op=['n3','n8','n11']),
   dict(t='escucha', id='n12', op=['n12','n2','n10']),
   dict(t='parejas', ids=['n3','n5','n9','n12']),
   dict(t='repite', id='name_a'),
   dict(t='frase', id='age_q', extra=['your','is']),
 ]),
 dict(id='l2', titulo='Days of the week', emoji='📅', pasos=[
   dict(t='aprende', ids=['d_mon','d_tue','d_wed','d_thu','d_fri','d_sat','d_sun']),
   dict(t='escucha', id='d_thu', op=['d_tue','d_thu','d_sat']),
   dict(t='escucha', id='d_wed', op=['d_wed','d_mon','d_fri']),
   dict(t='orden', ids=['d_mon','d_tue','d_wed','d_thu','d_fri','d_sat','d_sun']),
   dict(t='pregunta', q='after_wed', op=['d_thu','d_tue','d_sun'], ok='d_thu'),
   dict(t='pregunta', q='after_sat', op=['d_mon','d_sun','d_fri'], ok='d_sun'),
   dict(t='aprende', ids=['today_q','today_tue','weekend']),
   dict(t='pregunta', q='today_q', cal='fri', op=['today_tue','today_fri','today_sun'], ok='today_fri'),
   dict(t='pregunta', q='today_q', cal='sun', op=['today_sun','today_fri','today_tue'], ok='today_sun'),
   dict(t='frase', id='today_tue', extra=['is','day']),
   dict(t='repite', id='today_q'),
 ]),
 dict(id='l3', titulo="What's the weather like?", emoji='🌦️', pasos=[
   dict(t='aprende', ids=['w_sunny','w_rainy','w_windy','w_snowy','w_cloudy','w_hot','w_cold']),
   dict(t='escucha', id='w_windy', op=['w_windy','w_sunny','w_snowy']),
   dict(t='escucha', id='w_cold', op=['w_hot','w_cloudy','w_cold']),
   dict(t='parejas', ids=['w_sunny','w_rainy','w_snowy','w_hot']),
   dict(t='pregunta', q='weather_q', img='🌧️', op=['w_rainy','w_sunny','w_hot'], ok='w_rainy'),
   dict(t='aprende', ids=['c_sunglasses','c_scarf','c_umbrella','c_jacket','c_boots']),
   dict(t='pregunta', q='need_rain', op=['c_umbrella','c_sunglasses','c_scarf'], ok='c_umbrella'),
   dict(t='pregunta', q='need_cold', op=['c_sunglasses','c_scarf','c_umbrella'], ok='c_scarf'),
   dict(t='pregunta', q='need_sun', op=['c_boots','c_jacket','c_sunglasses'], ok='c_sunglasses'),
   dict(t='frase', id='put_scarf', extra=['sunny']),
   dict(t='repite', id='weather_q'),
 ]),
 dict(id='l4', titulo='Looking after Chewie', emoji='🌻', pasos=[
   dict(t='aprende', ids=['ch_feed','ch_water','ch_clean','ch_play','ch_sand','ch_gentle']),
   dict(t='escucha', id='ch_clean', op=['ch_play','ch_clean','ch_feed']),
   dict(t='parejas', ids=['ch_feed','ch_water','ch_sand','ch_gentle']),
   dict(t='aprende', ids=['m_feed','mn_wash','mn_wake']),
   dict(t='dos', id='m_water', hueco='must', bot=['must',"mustn't"]),
   dict(t='dos', id='mn_squeeze', hueco="mustn't", bot=['must',"mustn't"]),
   dict(t='dos', id='mn_wash', hueco="mustn't", bot=['must',"mustn't"]),
   dict(t='dos', id='m_clean', hueco='must', bot=['must',"mustn't"]),
   dict(t='pregunta', q='why_feed', op=['b_hungry','b_thirsty','b_tired'], ok='b_hungry'),
   dict(t='pregunta', q='why_water', op=['b_tired','b_hungry','b_thirsty'], ok='b_thirsty'),
   dict(t='frase', id='we_feed', extra=['mustn\'t','him']),
   dict(t='repite', id='mn_wash'),
 ]),
 dict(id='l5', titulo='What are you doing?', emoji='🎨', pasos=[
   dict(t='aprende', ids=['a_read','a_draw','a_game','a_music','a_tv','a_phone']),
   dict(t='escucha', id='a_music', op=['a_music','a_tv','a_read']),
   dict(t='escucha', id='a_phone', op=['a_game','a_draw','a_phone']),
   dict(t='parejas', ids=['a_read','a_draw','a_game','a_tv']),
   dict(t='pregunta', q='doing_q', img='🎨', op=['a_read','a_draw','a_tv'], ok='a_draw'),
   dict(t='aprende', ids=['h_wheel','h_sleep','h_eat']),
   dict(t='pregunta', q='chewie_q', img='🐹🛞', op=['h_wheel','h_sleep','h_eat'], ok='h_wheel'),
   dict(t='pregunta', q='chewie_q', img='🐹😴', op=['h_eat','h_wheel','h_sleep'], ok='h_sleep'),
   dict(t='dos', id='x_bed', bot=['chore','fun'], ok='chore'),
   dict(t='dos', id='x_draw', bot=['chore','fun'], ok='fun'),
   dict(t='dos', id='x_rubbish', bot=['chore','fun'], ok='chore'),
   dict(t='frase', id='a_music', extra=['TV']),
   dict(t='repite', id='doing_q'),
 ]),
 dict(id='l6', titulo="Story: Chewie's week", emoji='📖', pasos=[
   dict(t='historia', ids=[s[0] for s in STORY]),
   dict(t='pregunta', q='sq_mon', op=['h_sleep','h_wheel','s_reading'], ok='h_wheel'),
   dict(t='pregunta', q='sq_wed', op=['w_sunny','w_snowy','w_windy'], ok='w_windy'),
   dict(t='pregunta', q='sq_sat', op=['b_thirsty','b_tired','b_hungry'], ok='b_thirsty'),
   dict(t='pregunta', q='sq_sun', op=['c_scarf','seeds','book'], ok='seeds'),
   dict(t='repite', id='s7'),
 ]),
]
# Ilustraciones: img/u01/<id>.webp si existe; si no, las equivalencias de abajo; si no, el emoji provisional.
IMG = {'h_wheel':'img/chewie/rueda.webp','h_sleep':'img/chewie/casita.webp','h_eat':'img/chewie/pipas.webp',
       'b_hungry':'img/chewie/hambre.webp','b_thirsty':'img/chewie/sed.webp','b_tired':'img/chewie/cansado.webp',
       's_reading':'img/chewie/leyendo.webp','x_game':'img/u01/a_game.webp','x_draw':'img/u01/a_draw.webp',
       'need_rain':'img/u01/w_rainy.webp','need_cold':'img/u01/w_snowy.webp','need_sun':'img/u01/w_sunny.webp',
       'put_scarf':'img/u01/c_scarf.webp','m_feed':'img/u01/ch_feed.webp','m_water':'img/u01/ch_water.webp',
       'm_clean':'img/u01/ch_clean.webp','we_feed':'img/u01/ch_feed.webp',
       'why_feed':'img/u01/ch_feed.webp','why_water':'img/chewie/sed.webp'}
for k, d in D.items():
    if d.get('txt'): continue
    f = 'img/u01/%s.webp' % k
    if os.path.exists(f): d['img'] = f
    elif k in IMG and os.path.exists(IMG[k]): d['img'] = IMG[k]
PIMG = {'🌧️':'img/u01/w_rainy.webp','🎨':'img/u01/a_draw.webp','🐹🛞':'img/chewie/rueda.webp','🐹😴':'img/chewie/casita.webp'}
for l in L:
    for p in l['pasos']:
        if p.get('img') in PIMG: p['img'] = PIMG[p['img']]
# Palabra clave para los juegos de deletrear (sopa de letras, crucigrama): dibujo + audio → palabra
W = {'hello':'hello','w_sunny':'sunny','w_rainy':'rainy','w_windy':'windy','w_snowy':'snowy','w_cloudy':'cloudy','w_hot':'hot','w_cold':'cold',
     'c_scarf':'scarf','c_umbrella':'umbrella','c_jacket':'jacket','c_boots':'boots','c_sunglasses':'sunglasses',
     'ch_feed':'feed','ch_water':'water','ch_clean':'clean','ch_play':'play','ch_sand':'sand','mn_wash':'wash',
     'b_hungry':'hungry','b_thirsty':'thirsty','b_tired':'tired','h_sleep':'sleep','h_eat':'eat','h_wheel':'wheel',
     'a_read':'read','a_draw':'draw','a_music':'music','a_phone':'phone','x_bed':'bed','seeds':'seeds','book':'book','weekend':'weekend'}
W.update({'n%d' % i: n for i, n in enumerate(NUM, 1)})
W.update({'d_' + k: en.lower() for k, en, es in DAYS})
for k, w in W.items():
    if k in D: D[k]['w'] = w
# Chewie says: órdenes que se oyen y hay que tocar el dibujo correcto. 'l' = lección que enseña esas palabras.
MANDA = [
 ('m_umbrella', "Touch the umbrella!", 'Toca el paraguas', ['c_umbrella'], 'l3'),
 ('m_scarf', "Touch the scarf!", 'Toca la bufanda', ['c_scarf'], 'l3'),
 ('m_boots', "Find the boots!", 'Encuentra las botas', ['c_boots'], 'l3'),
 ('m_jacket', "Where is the jacket?", '¿Dónde está la chaqueta?', ['c_jacket'], 'l3'),
 ('m_sunglasses', "Touch the sunglasses!", 'Toca las gafas de sol', ['c_sunglasses'], 'l3'),
 ('m_sun', "Touch the sun!", 'Toca el sol', ['w_sunny'], 'l3'),
 ('m_snow', "Find the snow!", 'Encuentra la nieve', ['w_snowy'], 'l3'),
 ('m_wind', "Find the wind!", 'Encuentra el viento', ['w_windy'], 'l3'),
 ('m_rain_need', "It's raining! What do you need?", '¡Llueve! ¿Qué necesitas?', ['c_umbrella'], 'l3'),
 ('m_cold_need', "It's cold and snowy! What do you need?", '¡Hace frío y nieva! ¿Qué necesitas?', ['c_scarf', 'c_jacket', 'c_boots'], 'l3'),
 ('m_hot_need', "It's sunny and hot! What do you need?", '¡Hace sol y calor! ¿Qué necesitas?', ['c_sunglasses'], 'l3'),
 ('m_hungry', "Chewie is hungry! Give him something to eat.", '¡Chewie tiene hambre! Dale algo de comer.', ['seeds', 'ch_feed'], 'l4'),
 ('m_thirsty', "Chewie is thirsty! What does he need?", '¡Chewie tiene sed! ¿Qué necesita?', ['ch_water'], 'l4'),
 ('m_mustnt', "Find something you mustn't do!", '¡Encuentra algo que no debes hacer!', ['mn_wash', 'mn_squeeze'], 'l4'),
 ('m_clean', "Who is cleaning the cage?", '¿Quién está limpiando la jaula?', ['ch_clean'], 'l4'),
 ('m_reading', "Find someone reading!", '¡Encuentra a alguien leyendo!', ['a_read'], 'l5'),
 ('m_music', "Find someone listening to music!", '¡Encuentra a alguien escuchando música!', ['a_music'], 'l5'),
 ('m_drawing', "Find someone drawing!", '¡Encuentra a alguien dibujando!', ['a_draw'], 'l5'),
 ('m_phone', "Who is talking on the phone?", '¿Quién está hablando por teléfono?', ['a_phone'], 'l5'),
 ('m_chore', "Find a chore!", '¡Encuentra una tarea de casa!', ['x_bed', 'x_rubbish'], 'l5'),
 ('m_sleeping', "Chewie is tired. Find him sleeping!", 'Chewie está cansado. ¡Encuéntralo durmiendo!', ['h_sleep'], 'l5'),
 ('m_seven', "Find the number seven!", '¡Encuentra el número siete!', ['n7'], 'l1'),
 ('m_twelve', "Find the number twelve!", '¡Encuentra el número doce!', ['n12'], 'l1'),
 ('m_nine', "Touch number nine!", '¡Toca el número nueve!', ['n9'], 'l1'),
 ('m_friday', "Find Friday!", '¡Encuentra el viernes!', ['d_fri'], 'l2'),
 ('m_weekend', "Find a day of the weekend!", '¡Encuentra un día del fin de semana!', ['d_sat', 'd_sun'], 'l2'),
 ('m_after_mon', "What day comes after Monday?", '¿Qué día viene después del lunes?', ['d_tue'], 'l2'),
]
for k, en, es, ok, l in MANDA:
    D[k] = dict(en=en, es=es, voz='chewie')
# Dibujos que NO pueden salir como distractor en cada orden (porque también serían respuesta válida)
NO = {
 'm_chore': ['chore','ch_feed','ch_water','ch_clean','ch_play','ch_sand','ch_gentle','m_feed','m_water','m_clean','we_feed'],
 'm_hungry': ['h_eat','m_feed','we_feed','b_hungry'],
 'm_thirsty': ['m_water','b_thirsty','why_water'],
 'm_mustnt': ['mn_wake'],
 'm_sleeping': ['mn_wake','b_tired'],
 'm_clean': ['m_clean','chore'],
 'm_sun': ['w_hot','need_sun'],
 'm_snow': ['w_cold','need_cold'],
 'm_reading': ['s_reading','book'],
 'm_rain_need': ['need_rain'],
 'm_cold_need': ['need_cold','put_scarf'],
 'm_hot_need': ['need_sun'],
}
MANDA_J = [dict(id=k, ok=ok, l=l, no=NO.get(k) or None) for k, en, es, ok, l in MANDA]
MANDA_J = [{a: b for a, b in m.items() if b} for m in MANDA_J]
for l in L:
    f = 'img/u01/lec_%s.webp' % l['id']
    if os.path.exists(f): l['icono'] = f
U = dict(id='u01', curso='pampaul', titulo="Chewie's Week", sub='Me · Days · Weather · Chores · Free time',
         emoji='🐹', dic=D, lecciones=L, manda=MANDA_J)
# comprobación: todo id usado existe
for l in L:
    for p in l['pasos']:
        for k in ['id','q','ok']:
            if k in p and p['t'] != 'dos' or (k == 'id' and k in p):
                v = p.get(k)
                if v and v not in D and v not in ('chore','fun'): raise SystemExit('Falta %s en %s' % (v, l['id']))
        for k in ['ids','op','bot']:
            for v in p.get(k, []):
                if k == 'bot' and p.get('hueco'): continue
                if v not in D: raise SystemExit('Falta %s en %s' % (v, l['id']))
os.makedirs('content/pampaul', exist_ok=True)
json.dump(U, open('content/pampaul/u01.json', 'w'), ensure_ascii=False, indent=1)
print('ok', len(D), 'entradas,', sum(len(l['pasos']) for l in L), 'pasos')
