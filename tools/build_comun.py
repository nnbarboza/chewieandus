# Genera content/comun.json: frases de Chewie para la interfaz, tienda de la casa y glosario (palabra → traducción).
import json, os
UI = {
 'learn':  ("Listen and learn!", 'Escucha y aprende'),
 'listen': ("Listen and find!", 'Escucha y encuentra'),
 'match':  ("Find the pairs!", 'Encuentra las parejas'),
 'build':  ("Build the sentence!", 'Construye la frase'),
 'answer': ("Choose the answer!", 'Elige la respuesta'),
 'must':   ("Must or mustn't?", '¿Debes o no debes?'),
 'pick':   ("Choose the right one!", 'Elige la correcta'),
 'order':  ("Put them in order!", 'Ponlos en orden'),
 'repeat': ("Now you! Repeat after me.", '¡Ahora tú! Repite después de mí'),
 'story':  ("Story time!", '¡Hora del cuento!'),
 'great':  ("Great job!", '¡Muy bien!'),
 'super':  ("Super!", '¡Genial!'),
 'yes':    ("Yes! Well done!", '¡Sí! ¡Bien hecho!'),
 'oops':   ("Oops! Try again!", '¡Ups! Prueba otra vez'),
 'finish': ("You did it! Look at all your seeds!", '¡Lo lograste! ¡Mira cuántas pipas!'),
 'hi':     ("Hi! Ready for a new adventure?", '¡Hola! ¿Lista para una nueva aventura?'),
 'review': ("Let's practise the tricky words!", '¡Practiquemos las palabras difíciles!'),
 'chest':  ("Wow! A treasure chest!", '¡Hala! ¡Un cofre del tesoro!'),
 'thanks': ("Thank you! I love it!", '¡Gracias! ¡Me encanta!'),
 'house':  ("This is my house!", '¡Esta es mi casa!'),
 'front':  ("Bring it to the front!", '¡Tráelo delante!'),
 'back':   ("Send it to the back!", '¡Mándalo atrás!'),
 'away':   ("Put it away!", '¡Guárdalo!'),
 'drag':   ("Drag the things around my cage!", '¡Arrastra las cosas por mi jaula!'),
 'medal':  ("Wow! You got a new medal!", '¡Hala! ¡Una medalla nueva!'),
 'treasure': ("A treasure for my cage!", '¡Un tesoro para mi jaula!'),
 'friends': ("Look at my friends!", '¡Mira a mis amigos!'),
}
CASA = [  # id, en, es, emoji, precio (0 = tesoro del cofre), tipo (obj|ropa), ancho (% de la jaula), x, y (pie del objeto, %)
 ('bowl','a bowl of seeds','un cuenco de pipas','🥣',8,'obj',10,78,84),
 ('bottle','a water bottle','un bebedero','🍼',8,'obj',7,88,52),
 ('flower','a sunflower','un girasol','🌻',6,'obj',9,14,80),
 ('wheel','a wheel','una rueda','🛞',12,'obj',24,50,74),
 ('ladder','a ladder','una escalera','🪜',12,'obj',12,32,70),
 ('house','a little house','una casita','🏠',15,'obj',22,22,78),
 ('book','a book','un libro','📖',12,'obj',8,62,88),
 ('ball','a ball','una pelota','⚽',10,'obj',7,40,88),
 ('scarf','a scarf','una bufanda','🧣',20,'ropa',0,0,0),
 ('sunglasses','sunglasses','gafas de sol','🕶️',25,'ropa',0,0,0),
 ('hat','a hat','un sombrero','🎩',25,'ropa',0,0,0),
 ('crown','a crown','una corona','👑',40,'ropa',0,0,0),
 # tesoros: solo salen del cofre semanal
 ('golden_wheel','a golden wheel','una rueda dorada','✨',0,'obj',24,70,74),
 ('castle','a castle','un castillo','🏰',0,'obj',26,30,76),
 ('rocket','a rocket','un cohete','🚀',0,'obj',15,84,74),
 ('balloon','a hot-air balloon','un globo aerostático','🎈',0,'obj',15,62,46),
 ('treehouse','a treehouse','una casa del árbol','🌳',0,'obj',24,18,62),
 ('pirate_ship','a pirate ship','un barco pirata','⛵',0,'obj',24,56,86),
 ('pirate_hat','a pirate hat','un sombrero pirata','🏴‍☠️',0,'ropa',0,0,0),
 ('wizard_hat','a wizard hat','un sombrero de mago','🧙',0,'ropa',0,0,0),
 ('cape','a superhero cape','una capa de superhéroe','🦸',0,'ropa',0,0,0),
]
G = '''a=un/una;an=un/una;the=el/la;i=yo;i'm=yo soy/estoy;you=tú;he=él;he's=él es/está;she=ella;she's=ella es/está;we=nosotros;my=mi;your=tu;his=su (de él);her=su (de ella);him=él/lo;me=me/mí;
is=es/está;are=son/están;it's=es/está/hace;what's=¿qué es?;what=qué;who=quién;where=dónde;why=por qué;how=cómo;because=porque;and=y;or=o;in=en;on=en/sobre;to=a/para;with=con;from=de/desde;after=después de;every=cada;
hello=hola;hi=hola;name=nombre;name's=nombre es;nice=encantado;meet=conocer;old=de edad/viejo;months=meses;years=años;come=venir;comes=viene;family=familia;syrian=sirio;syria=Siria;hamster=hámster;hamsters=hámsters;
day=día;days=días;today=hoy;week=semana;weekend=fin de semana;comes=viene;monday=lunes;tuesday=martes;wednesday=miércoles;thursday=jueves;friday=viernes;saturday=sábado;sunday=domingo;
weather=el tiempo;like=como;sunny=soleado;rainy=lluvioso;windy=ventoso;snowy=nevado;cloudy=nublado;hot=caliente/calor;cold=frío;need=necesitar;do=hacer;putting=poniendo;scarf=bufanda;umbrella=paraguas;jacket=chaqueta;boots=botas;sunglasses=gafas de sol;
must=tener que/deber;mustn't=no deber;have=tener;feed=dar de comer;give=dar;gives=da;water=agua;fresh=fresca;clean=limpiar;cage=jaula;play=jugar;sand=arena;bath=baño;gentle=suave/con cuidado;wash=lavar;wake=despertar;up=arriba;sleep=dormir;squeeze=apretar;
hungry=con hambre;thirsty=con sed;tired=cansado;reading=leyendo;drawing=dibujando;playing=jugando;game=juego;video=vídeo;listening=escuchando;music=música;watching=viendo;tv=tele;talking=hablando;phone=teléfono;doing=haciendo;
running=corriendo;wheel=rueda;sleeping=durmiendo;eating=comiendo;seeds=pipas/semillas;sunflower=girasol;chore=tarea de casa;fun=diversión;make=hacer;bed=cama;rubbish=basura;take=llevar/sacar;out=fuera;draw=dibujar;picture=dibujo;
book=libro;little=pequeño/a;house=casa;drinking=bebiendo;surprise=sorpresa;yummy=¡qué rico!;get=recibir;great=genial;job=trabajo;well=bien;done=hecho;try=intentar;again=otra vez;listen=escucha;learn=aprende;find=encuentra;pairs=parejas;
build=construye;sentence=frase;choose=elige;answer=respuesta;repeat=repite;now=ahora;story=cuento;time=hora/tiempo;ready=preparado/a;new=nuevo/a;adventure=aventura;practise=practicar;tricky=difícil;words=palabras;love=encantar;thank=gracias;wow=¡hala!;treasure=tesoro;chest=cofre;look=mira;all=todos;did=hiciste;right=correcta;order=orden;put=pon;them=los/las;one=uno;
two=dos;three=tres;four=cuatro;five=cinco;six=seis;seven=siete;eight=ocho;nine=nueve;ten=diez;eleven=once;twelve=doce;at=en;home=casa;eight=ocho'''
glos = {}
for par in G.replace('\n', '').split(';'):
    if '=' in par: k, v = par.split('=', 1); glos[k.strip()] = v.strip()
json.dump(dict(ui={k: dict(en=a, es=b) for k, (a, b) in UI.items()},
               casa=[dict(id=i, en=a, es=b, img=('img/casa/%s.webp' % i if os.path.exists('img/casa/%s.webp' % i) else c), precio=p, tipo=t,
            ancho=w, x=x, y=y, tesoro=(p == 0) or None) for i, a, b, c, p, t, w, x, y in CASA],
               glos=glos), open('content/comun.json', 'w'), ensure_ascii=False, indent=1)
print('ok', len(glos), 'palabras')
