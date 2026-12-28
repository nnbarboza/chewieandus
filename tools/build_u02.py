# Genera content/pampaul/u02.json — Unidad 2: Around Town (historia 2 de Pam&Paul, con historias propias de Chewie).
# Editar aquí y ejecutar: python3 tools/build_u02.py && python3 tools/build_textos.py
import json, os
D = {}
def e(id, en, es, img='', txt=False, voz=None):
    D[id] = {k: v for k, v in dict(en=en, es=es, img=img, txt=txt or None, voz=voz).items() if v}

# L1 Birthdays: los meses
MESES = [('jan','January','enero'),('feb','February','febrero'),('mar','March','marzo'),('apr','April','abril'),('may','May','mayo'),('jun','June','junio'),
         ('jul','July','julio'),('aug','August','agosto'),('sep','September','septiembre'),('oct','October','octubre'),('nov','November','noviembre'),('dec','December','diciembre')]
for k, en, es in MESES:
    e('m_' + k, en, es, en[:3], txt=True)
e('bday_q', 'When is your birthday?', '¿Cuándo es tu cumpleaños?', voz='chewie')
e('bday_may', "My birthday is in May.", 'Mi cumpleaños es en mayo.', '🎂')
e('happy_bday', 'Happy birthday!', '¡Feliz cumpleaños!', '🎉')
e('chewie_bday_q', "Chewie was born in April. When is his birthday?", 'Chewie nació en abril. ¿Cuándo es su cumpleaños?', '🐹', voz='chewie')
e('in_apr', "It's in April.", 'Es en abril.')
e('in_aug', "It's in August.", 'Es en agosto.')
e('in_dec', "It's in December.", 'Es en diciembre.')
e('after_mar', 'What month comes after March?', '¿Qué mes viene después de marzo?', voz='chewie')
e('months_q', 'How many months are there in a year?', '¿Cuántos meses tiene un año?', voz='chewie')
e('twelve_m', 'There are twelve months.', 'Hay doce meses.', '📅')
e('ten_m', 'There are ten months.', 'Hay diez meses.')
e('seven_m', 'There are seven months.', 'Hay siete meses.')

# L2 Shops in town
TIENDAS = [('baker',"the baker's",'la panadería','🥖'),('butcher',"the butcher's",'la carnicería','🥩'),('green',"the greengrocer's",'la frutería','🥕'),
           ('fish',"the fishmonger's",'la pescadería','🐟'),('toy','the toy shop','la juguetería','🧸'),('news',"the newsagent's",'el quiosco','📰'),
           ('super','the supermarket','el supermercado','🛒'),('hair',"the hairdresser's",'la peluquería','💇'),('gym','the gym','el gimnasio','🏋️'),
           ('petrol','the petrol station','la gasolinera','⛽')]
for k, en, es, im in TIENDAS:
    e('sh_' + k, en, es, im)
e('where_chewie', 'Where is Chewie?', '¿Dónde está Chewie?', voz='chewie')
e('at_toy', "He's at the toy shop.", 'Está en la juguetería.')
e('at_gym', "He's at the gym.", 'Está en el gimnasio.')
e('at_baker', "He's at the baker's.", 'Está en la panadería.')

# L3 Where can I buy...?
COSAS = [('bread','bread','pan','🍞'),('sausages','sausages','salchichas','🌭'),('apples','apples','manzanas','🍎'),
         ('fishes','fish','pescado','🐠'),('teddy','a teddy bear','un osito','🧸'),('comic','a comic','un cómic','📖')]
for k, en, es, im in COSAS:
    e('b_' + k, en.capitalize() if not en.startswith('a ') else en[0].upper() + en[1:], es.capitalize(), im)
e('q_bread', 'Where can I buy bread?', '¿Dónde puedo comprar pan?', '🍞', voz='chewie')
e('q_sausages', 'Where can I buy sausages?', '¿Dónde puedo comprar salchichas?', '🌭', voz='chewie')
e('q_apples', 'Where can I buy apples?', '¿Dónde puedo comprar manzanas?', '🍎', voz='chewie')
e('q_comic', 'Where can I buy a comic?', '¿Dónde puedo comprar un cómic?', '📖', voz='chewie')
e('ans_bread', "You can buy bread at the baker's.", 'Puedes comprar pan en la panadería.', '🥖')
for k, en, es, im in TIENDAS[:7]:
    e('at_' + k + '_s', 'At ' + en + '.', 'En ' + es + '.', im)
e('yes_can', "Yes, you can!", '¡Sí, puedes!', '👍')
e('no_cant', "No, you can't!", '¡No, no puedes!', '👎')
e('c_fish_toy', 'Can you buy fish at the toy shop?', '¿Puedes comprar pescado en la juguetería?', '🐟', voz='chewie')
e('c_apples_green', "Can you buy apples at the greengrocer's?", '¿Puedes comprar manzanas en la frutería?', '🍎', voz='chewie')
e('c_bread_gym', 'Can you buy bread at the gym?', '¿Puedes comprar pan en el gimnasio?', '🍞', voz='chewie')
e('c_comic_news', "Can you buy a comic at the newsagent's?", '¿Puedes comprar un cómic en el quiosco?', '📖', voz='chewie')

# L4 Let's make a cake
ING = [('flour','flour','harina','🌾'),('eggs','eggs','huevos','🥚'),('milk','milk','leche','🥛'),('sugar','sugar','azúcar','🧂'),
       ('butter','butter','mantequilla','🧈'),('chocolate','chocolate','chocolate','🍫'),('strawberries','strawberries','fresas','🍓'),('candles','candles','velas','🕯️')]
for k, en, es, im in ING:
    e('i_' + k, en.capitalize(), es.capitalize(), im)
e('cake', 'a birthday cake', 'una tarta de cumpleaños', '🎂')
e('need_q', 'What do you need to make a cake?', '¿Qué necesitas para hacer una tarta?', '🎂', voz='chewie')
e('need_flour', 'You need flour, eggs and milk.', 'Necesitas harina, huevos y leche.', '🌾')
e('need_fish', 'You need fish and petrol.', 'Necesitas pescado y gasolina.', '🐟')
e('need_comic', 'You need a comic and a teddy.', 'Necesitas un cómic y un osito.', '📖')
e('n_milk', 'You need milk to make a cake.', 'Necesitas leche para hacer una tarta.', '🥛')
e('n_sausages', 'You need sausages to make a cake.', 'Necesitas salchichas para hacer una tarta.', '🌭')
e('n_eggs', 'You need eggs to make a cake.', 'Necesitas huevos para hacer una tarta.', '🥚')
e('n_flour', 'You need flour to make a cake.', 'Necesitas harina para hacer una tarta.', '🌾')
e('true', 'True', 'Verdadero', '✅')
e('false', 'False', 'Falso', '❌')

# L5 Turn left!
e('d_straight', 'Go straight on.', 'Sigue recto.', '⬆️')
e('d_left', 'Turn left.', 'Gira a la izquierda.', '⬅️')
e('d_right', 'Turn right.', 'Gira a la derecha.', '➡️')
# Solo para juegos (Guide Chewie y Shopping list), no salen en lecciones
e('on_left', "It's on your left.", 'Está a tu izquierda.')
e('on_right', "It's on your right.", 'Está a tu derecha.')
e('i_need', "Can you help me? I need…", '¿Me ayudas? Necesito…', voz='chewie')
e('excuse', "Excuse me, where is the baker's?", 'Perdona, ¿dónde está la panadería?', '🥖', voz='chewie')
e('next_to', "The toy shop is next to the baker's.", 'La juguetería está al lado de la panadería.', '🧸🥖')
e('in_front', "The gym is in front of the supermarket.", 'El gimnasio está delante del supermercado.', '🏋️🛒')
e('w_toy_q', 'Where is the toy shop?', '¿Dónde está la juguetería?', '🧸', voz='chewie')
e('w_gym_q', 'Where is the gym?', '¿Dónde está el gimnasio?', '🏋️', voz='chewie')
e('go_left', "Turn left and go straight on.", 'Gira a la izquierda y sigue recto.')

# L6 How do you feel?
SENT = [('happy',"I'm happy.",'Estoy contenta.','😊'),('sad',"I'm sad.",'Estoy triste.','😢'),('angry',"I'm angry.",'Estoy enfadada.','😠'),
        ('scared',"I'm scared.",'Tengo miedo.','😨'),('tired',"I'm tired.",'Estoy cansada.','🥱'),('ill',"I'm ill.",'Estoy enferma.','🤒'),
        ('cold',"I'm cold.",'Tengo frío.','🥶'),('hot',"I'm hot.",'Tengo calor.','🥵')]
for k, en, es, im in SENT:
    e('f_' + k, en, es, im)
e('feel_q', 'How do you feel?', '¿Cómo te sientes?', voz='chewie')
REAC = [('smile',"She's smiling.",'Está sonriendo.','😄'),('cry',"She's crying.",'Está llorando.','😭'),('stamp',"He's stamping his feet.",'Está dando pisotones.','🦶'),
        ('shiver',"He's shivering.",'Está tiritando.','🥶'),('sneeze',"She's sneezing.",'Está estornudando.','🤧'),('yawn',"He's yawning.",'Está bostezando.','🥱')]
for k, en, es, im in REAC:
    e('r_' + k, en, es, im)
e('why_cry', 'Why is she crying?', '¿Por qué está llorando?', '😭', voz='chewie')
e('why_shiver', 'Why is he shivering?', '¿Por qué está tiritando?', '🥶', voz='chewie')
e('why_stamp', 'Why is he stamping his feet?', '¿Por qué da pisotones?', '🦶', voz='chewie')
for k, en, es in [('sad',"Because she's sad.",'Porque está triste.'),('cold',"Because he's cold.",'Porque tiene frío.'),('angry',"Because he's angry.",'Porque está enfadado.'),
                  ('happy',"Because she's happy.",'Porque está contenta.'),('hot',"Because he's hot.",'Porque tiene calor.')]:
    e('bc_' + k, en, es)
e('why_you', 'Why are you crying?', '¿Por qué lloras?', '😭')

# L7 Story: Chewie goes shopping
STORY = [
 ('s1', "Today is Gina's birthday! Chewie wants to make a cake.", '¡Hoy es el cumpleaños de Gina! Chewie quiere hacer una tarta.', '🎂🐹'),
 ('s2', "He needs flour, eggs and milk.", 'Necesita harina, huevos y leche.', '🌾🥚🥛'),
 ('s3', "First, he goes to the supermarket. He buys flour and milk.", 'Primero va al supermercado. Compra harina y leche.', '🛒🌾🥛'),
 ('s4', "Then he turns left. He buys strawberries at the greengrocer's.", 'Luego gira a la izquierda. Compra fresas en la frutería.', '⬅️🍓'),
 ('s5', "Oh no! The baker's is closed. Chewie is sad.", '¡Oh, no! La panadería está cerrada. Chewie está triste.', '🥖🔒😢'),
 ('s6', "He goes straight on. The toy shop is next to the gym. He buys a present.", 'Sigue recto. La juguetería está al lado del gimnasio. Compra un regalo.', '⬆️🧸🎁'),
 ('s7', "Chewie makes the cake. He's tired and very hot!", 'Chewie hace la tarta. ¡Está cansado y tiene mucho calor!', '🎂🥵'),
 ('s8', "Gina is very happy. She's smiling. Happy birthday, Gina!", 'Gina está muy contenta. Está sonriendo. ¡Feliz cumpleaños, Gina!', '👧😄🎉'),
]
for k, en, es, im in STORY:
    e(k, en, es, im, voz='chewie')
e('sq_super', 'What does Chewie buy at the supermarket?', '¿Qué compra Chewie en el supermercado?', voz='chewie')
e('sq_sad', 'Why is Chewie sad?', '¿Por qué está triste Chewie?', voz='chewie')
e('sq_toy', 'Where is the toy shop?', '¿Dónde está la juguetería?', voz='chewie')
e('sq_gina', 'How does Gina feel?', '¿Cómo se siente Gina?', voz='chewie')
e('sa_flour', 'Flour and milk.', 'Harina y leche.', '🌾🥛')
e('sa_fish', 'Fish and sausages.', 'Pescado y salchichas.', '🐟🌭')
e('sa_teddy', 'A teddy bear.', 'Un osito.', '🧸')
e('sa_closed', "Because the baker's is closed.", 'Porque la panadería está cerrada.', '🔒')
e('sa_cold', "Because he's cold.", 'Porque tiene frío.', '🥶')
e('sa_tired', "Because he's tired.", 'Porque está cansado.', '🥱')
e('sa_next_gym', "It's next to the gym.", 'Está al lado del gimnasio.', '🏋️')
e('sa_front_super', "It's in front of the supermarket.", 'Está delante del supermercado.', '🛒')
e('sa_happy', "She's happy.", 'Está contenta.', '😄')
e('sa_angry', "She's angry.", 'Está enfadada.', '😠')
e('sa_ill', "She's ill.", 'Está enferma.', '🤒')

M = lambda *ids: ['m_' + i for i in ids]
L = [
 dict(id='l1', titulo='Birthdays', emoji='🎂', pasos=[
   dict(t='aprende', ids=M('jan','feb','mar','apr','may','jun')),
   dict(t='orden', ids=M('jan','feb','mar','apr','may','jun')),
   dict(t='aprende', ids=M('jul','aug','sep','oct','nov','dec')),
   dict(t='orden', ids=M('jul','aug','sep','oct','nov','dec')),
   dict(t='escucha', id='m_oct', op=M('aug','oct','dec')),
   dict(t='escucha', id='m_may', op=M('may','mar','jan')),
   dict(t='pregunta', q='after_mar', op=M('feb','apr','may'), ok='m_apr'),
   dict(t='aprende', ids=['bday_q','bday_may','happy_bday']),
   dict(t='pregunta', q='chewie_bday_q', op=['in_aug','in_apr','in_dec'], ok='in_apr'),
   dict(t='pregunta', q='months_q', op=['ten_m','twelve_m','seven_m'], ok='twelve_m'),
   dict(t='frase', id='bday_may', extra=['in','June']),
   dict(t='repite', id='happy_bday'),
 ]),
 dict(id='l2', titulo='Shops in town', emoji='🏪', pasos=[
   dict(t='aprende', ids=['sh_baker','sh_butcher','sh_green','sh_fish','sh_toy']),
   dict(t='escucha', id='sh_green', op=['sh_baker','sh_green','sh_fish']),
   dict(t='escucha', id='sh_butcher', op=['sh_butcher','sh_toy','sh_baker']),
   dict(t='aprende', ids=['sh_news','sh_super','sh_hair','sh_gym','sh_petrol']),
   dict(t='parejas', ids=['sh_news','sh_super','sh_hair','sh_gym']),
   dict(t='escucha', id='sh_petrol', op=['sh_gym','sh_super','sh_petrol']),
   dict(t='escucha', id='sh_fish', op=['sh_fish','sh_news','sh_hair']),
   dict(t='pregunta', q='where_chewie', img='🐹🧸', op=['at_gym','at_toy','at_baker'], ok='at_toy'),
   dict(t='parejas', ids=['sh_baker','sh_toy','sh_fish','sh_petrol']),
   dict(t='repite', id='sh_green'),
 ]),
 dict(id='l3', titulo='Where can I buy…?', emoji='🛍️', pasos=[
   dict(t='aprende', ids=['b_bread','b_sausages','b_apples','b_fishes','b_teddy','b_comic']),
   dict(t='aprende', ids=['q_bread','ans_bread']),
   dict(t='pregunta', q='q_bread', op=['at_baker_s','at_butcher_s','at_toy_s'], ok='at_baker_s'),
   dict(t='pregunta', q='q_sausages', op=['at_green_s','at_butcher_s','at_news_s'], ok='at_butcher_s'),
   dict(t='pregunta', q='q_apples', op=['at_fish_s','at_super_s','at_green_s'], ok='at_green_s'),
   dict(t='pregunta', q='q_comic', op=['at_news_s','at_baker_s','at_fish_s'], ok='at_news_s'),
   dict(t='aprende', ids=['yes_can','no_cant']),
   dict(t='dos', id='c_fish_toy', bot=['yes_can','no_cant'], ok='no_cant'),
   dict(t='dos', id='c_apples_green', bot=['yes_can','no_cant'], ok='yes_can'),
   dict(t='dos', id='c_bread_gym', bot=['yes_can','no_cant'], ok='no_cant'),
   dict(t='dos', id='c_comic_news', bot=['yes_can','no_cant'], ok='yes_can'),
   dict(t='frase', id='ans_bread', extra=['fish']),
   dict(t='repite', id='q_bread'),
 ]),
 dict(id='l4', titulo="Let's make a cake!", emoji='🧁', pasos=[
   dict(t='aprende', ids=['i_flour','i_eggs','i_milk','i_sugar']),
   dict(t='aprende', ids=['i_butter','i_chocolate','i_strawberries','i_candles']),
   dict(t='parejas', ids=['i_flour','i_eggs','i_milk','i_butter']),
   dict(t='escucha', id='i_sugar', op=['i_sugar','i_chocolate','i_candles']),
   dict(t='escucha', id='i_strawberries', op=['i_milk','i_strawberries','i_eggs']),
   dict(t='aprende', ids=['cake','need_q','need_flour']),
   dict(t='pregunta', q='need_q', op=['need_fish','need_flour','need_comic'], ok='need_flour'),
   dict(t='dos', id='n_milk', bot=['true','false'], ok='true'),
   dict(t='dos', id='n_sausages', bot=['true','false'], ok='false'),
   dict(t='dos', id='n_eggs', bot=['true','false'], ok='true'),
   dict(t='frase', id='n_flour', extra=['milk']),
   dict(t='repite', id='need_q'),
 ]),
 dict(id='l5', titulo='Turn left!', emoji='🧭', pasos=[
   dict(t='aprende', ids=['d_straight','d_left','d_right']),
   dict(t='escucha', id='d_left', op=['d_left','d_right','d_straight']),
   dict(t='escucha', id='d_right', op=['d_straight','d_left','d_right']),
   dict(t='escucha', id='d_straight', op=['d_right','d_straight','d_left']),
   dict(t='aprende', ids=['excuse','next_to','in_front']),
   dict(t='pregunta', q='w_toy_q', img='🧸🥖', op=['next_to','in_front'], ok='next_to'),
   dict(t='pregunta', q='w_gym_q', img='🏋️🛒', op=['next_to','in_front'], ok='in_front'),
   dict(t='frase', id='go_left', extra=['right']),
   dict(t='frase', id='next_to', extra=['in','front']),
   dict(t='repite', id='excuse'),
 ]),
 dict(id='l6', titulo='How do you feel?', emoji='😊', pasos=[
   dict(t='aprende', ids=['f_happy','f_sad','f_angry','f_scared']),
   dict(t='aprende', ids=['f_tired','f_ill','f_cold','f_hot']),
   dict(t='parejas', ids=['f_happy','f_sad','f_ill','f_cold']),
   dict(t='escucha', id='f_angry', op=['f_angry','f_scared','f_hot']),
   dict(t='pregunta', q='feel_q', img='🤒', op=['f_tired','f_ill','f_happy'], ok='f_ill'),
   dict(t='aprende', ids=['r_smile','r_cry','r_stamp','r_shiver','r_sneeze','r_yawn']),
   dict(t='escucha', id='r_sneeze', op=['r_yawn','r_sneeze','r_smile']),
   dict(t='pregunta', q='why_cry', op=['bc_happy','bc_sad','bc_hot'], ok='bc_sad'),
   dict(t='pregunta', q='why_shiver', op=['bc_cold','bc_angry','bc_happy'], ok='bc_cold'),
   dict(t='pregunta', q='why_stamp', op=['bc_hot','bc_sad','bc_angry'], ok='bc_angry'),
   dict(t='frase', id='why_you', extra=['is']),
   dict(t='repite', id='feel_q'),
 ]),
 dict(id='l7', titulo='Story: Chewie goes shopping', emoji='📖', pasos=[
   dict(t='historia', ids=[s[0] for s in STORY]),
   dict(t='pregunta', q='sq_super', op=['sa_fish','sa_flour','sa_teddy'], ok='sa_flour'),
   dict(t='pregunta', q='sq_sad', op=['sa_cold','sa_closed','sa_tired'], ok='sa_closed'),
   dict(t='pregunta', q='sq_toy', op=['sa_front_super','sa_next_gym'], ok='sa_next_gym'),
   dict(t='pregunta', q='sq_gina', op=['sa_angry','sa_ill','sa_happy'], ok='sa_happy'),
   dict(t='repite', id='s8'),
 ]),
]

# Ilustraciones: img/u02/<id>.webp si existe; si no, equivalencias; si no, emoji provisional.
IMG = {'b_apples':'img/casa/apple.webp','i_strawberries':'img/casa/strawberry.webp','b_teddy':'img/casa/teddy.webp',
       'at_baker_s':'img/u02/sh_baker.webp','at_butcher_s':'img/u02/sh_butcher.webp','at_green_s':'img/u02/sh_green.webp','at_fish_s':'img/u02/sh_fish.webp',
       'at_toy_s':'img/u02/sh_toy.webp','at_news_s':'img/u02/sh_news.webp','at_super_s':'img/u02/sh_super.webp',
       'q_bread':'img/u02/b_bread.webp','q_sausages':'img/u02/b_sausages.webp','q_apples':'img/casa/apple.webp','q_comic':'img/u02/b_comic.webp',
       'ans_bread':'img/u02/sh_baker.webp','c_fish_toy':'img/u02/b_fishes.webp','c_apples_green':'img/casa/apple.webp','c_bread_gym':'img/u02/b_bread.webp',
       'c_comic_news':'img/u02/b_comic.webp','n_milk':'img/u02/i_milk.webp','n_sausages':'img/u02/b_sausages.webp','n_eggs':'img/u02/i_eggs.webp','n_flour':'img/u02/i_flour.webp',
       'need_q':'img/u02/cake.webp','need_flour':'img/u02/i_flour.webp','need_fish':'img/u02/b_fishes.webp','need_comic':'img/u02/b_comic.webp',
       'r_smile':'img/u02/f_happy.webp','r_cry':'img/u02/f_sad.webp','r_stamp':'img/u02/f_angry.webp','r_shiver':'img/u02/f_cold.webp','r_sneeze':'img/u02/f_ill.webp','r_yawn':'img/u02/f_tired.webp',
       'why_cry':'img/u02/f_sad.webp','why_shiver':'img/u02/f_cold.webp','why_stamp':'img/u02/f_angry.webp','why_you':'img/u02/f_sad.webp',
       'sa_flour':'img/u02/i_flour.webp','sa_teddy':'img/casa/teddy.webp','sa_happy':'img/u02/f_happy.webp','sa_angry':'img/u02/f_angry.webp','sa_ill':'img/u02/f_ill.webp',
       'bday_may':'img/u02/cake.webp','happy_bday':'img/u02/present.webp','chewie_bday_q':'img/chewie/alegre.webp'}
for k, d in D.items():
    if d.get('txt'): continue
    f = 'img/u02/%s.webp' % k
    if os.path.exists(f): d['img'] = f
    elif k in IMG and os.path.exists(IMG[k]): d['img'] = IMG[k]

# Palabras para los juegos de deletrear
W = {'b_bread':'bread','b_sausages':'sausages','b_apples':'apples','b_fishes':'fish','b_comic':'comic','i_flour':'flour','i_eggs':'eggs','i_milk':'milk',
     'i_sugar':'sugar','i_butter':'butter','i_chocolate':'chocolate','i_candles':'candles','cake':'cake','sh_gym':'gym','sh_toy':'toys',
     'f_happy':'happy','f_sad':'sad','f_angry':'angry','f_scared':'scared','f_ill':'ill','d_left':'left','d_right':'right'}
W.update({'m_' + k: en.lower() for k, en, es in MESES})
for k, w in W.items():
    if k in D: D[k]['w'] = w

# Chewie says
MANDA = [
 ('m_go_baker', "Go to the baker's!", '¡Ve a la panadería!', ['sh_baker'], 'l2'),
 ('m_go_toy', "Find the toy shop!", '¡Encuentra la juguetería!', ['sh_toy'], 'l2'),
 ('m_go_super', "Where is the supermarket?", '¿Dónde está el supermercado?', ['sh_super'], 'l2'),
 ('m_go_petrol', "Find the petrol station!", '¡Encuentra la gasolinera!', ['sh_petrol'], 'l2'),
 ('m_go_hair', "Touch the hairdresser's!", '¡Toca la peluquería!', ['sh_hair'], 'l2'),
 ('m_buy_fish', "Where can you buy fish?", '¿Dónde puedes comprar pescado?', ['sh_fish'], 'l3'),
 ('m_buy_bread', "Where can you buy bread?", '¿Dónde puedes comprar pan?', ['sh_baker'], 'l3'),
 ('m_buy_comic', "Where can you buy a comic?", '¿Dónde puedes comprar un cómic?', ['sh_news'], 'l3'),
 ('m_find_sausages', "Find the sausages!", '¡Encuentra las salchichas!', ['b_sausages'], 'l3'),
 ('m_cake', "Find something to make a cake!", '¡Encuentra algo para hacer una tarta!', ['i_flour','i_eggs','i_milk','i_sugar','i_butter'], 'l4'),
 ('m_candles', "Find the candles for the cake!", '¡Encuentra las velas para la tarta!', ['i_candles'], 'l4'),
 ('m_choc', "Touch the chocolate!", '¡Toca el chocolate!', ['i_chocolate'], 'l4'),
 ('m_left', "Turn left!", '¡Gira a la izquierda!', ['d_left'], 'l5'),
 ('m_right', "Turn right!", '¡Gira a la derecha!', ['d_right'], 'l5'),
 ('m_straight', "Go straight on!", '¡Sigue recto!', ['d_straight'], 'l5'),
 ('m_sad', "Find someone sad!", '¡Encuentra a alguien triste!', ['f_sad'], 'l6'),
 ('m_happy', "Find someone happy!", '¡Encuentra a alguien contento!', ['f_happy'], 'l6'),
 ('m_ill', "Who is ill?", '¿Quién está enfermo?', ['f_ill'], 'l6'),
 ('m_angry', "Who is angry?", '¿Quién está enfadado?', ['f_angry'], 'l6'),
 ('m_scared', "Find someone scared!", '¡Encuentra a alguien con miedo!', ['f_scared'], 'l6'),
 ('m_april', "Find April!", '¡Encuentra abril!', ['m_apr'], 'l1'),
 ('m_after_june', "What month comes after June?", '¿Qué mes viene después de junio?', ['m_jul'], 'l1'),
 ('m_december', "Touch December!", '¡Toca diciembre!', ['m_dec'], 'l1'),
]
NO = {'m_cake': ['i_chocolate','i_strawberries','i_candles','cake','need_flour','n_flour','n_milk','n_eggs','sa_flour'],
      'm_buy_bread': ['ans_bread','at_baker_s'], 'm_buy_fish': ['at_fish_s'], 'm_buy_comic': ['at_news_s'],
      'm_go_baker': ['at_baker_s','ans_bread'], 'm_go_toy': ['at_toy_s'], 'm_go_super': ['at_super_s'],
      'm_sad': ['r_cry','why_cry','why_you'], 'm_happy': ['r_smile','sa_happy'], 'm_ill': ['r_sneeze','sa_ill'], 'm_angry': ['r_stamp','why_stamp','sa_angry'],
      'm_find_sausages': ['n_sausages','q_sausages'], 'm_choc': [], 'm_candles': []}
for k, en, es, ok, l in MANDA:
    D[k] = dict(en=en, es=es, voz='chewie')
MANDA_J = [{a: b for a, b in dict(id=k, ok=ok, l=l, no=NO.get(k) or None).items() if b} for k, en, es, ok, l in MANDA]

for l in L:
    f = 'img/u02/lec_%s.webp' % l['id']
    if os.path.exists(f): l['icono'] = f
    for p in l['pasos']:
        for k in ('id', 'q', 'ok'):
            if p.get(k) and p[k] not in D: raise SystemExit('Falta %s en %s' % (p[k], l['id']))
        for k in ('ids', 'op', 'bot'):
            for v in p.get(k, []):
                if v not in D: raise SystemExit('Falta %s en %s' % (v, l['id']))
U = dict(id='u02', curso='pampaul', titulo='Around Town', sub='Birthdays · Shops · Cake · Directions · Feelings',
         emoji='🏪', dic=D, lecciones=L, manda=MANDA_J)
os.makedirs('content/pampaul', exist_ok=True)
json.dump(U, open('content/pampaul/u02.json', 'w'), ensure_ascii=False, indent=1)
print('ok', len(D), 'entradas,', sum(len(l['pasos']) for l in L), 'pasos,', len(MANDA), 'órdenes')
