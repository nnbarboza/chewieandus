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
}
CASA = [  # id, en, es, emoji, precio, sitio (suelo|pared|chewie)
 ('bowl','a bowl of seeds','un cuenco de pipas','🥣',8,'suelo'),
 ('bottle','a water bottle','un bebedero','🍼',8,'pared'),
 ('flower','a sunflower','un girasol','🌻',6,'suelo'),
 ('wheel','a wheel','una rueda','🛞',12,'suelo'),
 ('ladder','a ladder','una escalera','🪜',12,'pared'),
 ('house','a little house','una casita','🏠',15,'suelo'),
 ('book','a book','un libro','📖',12,'suelo'),
 ('ball','a ball','una pelota','⚽',10,'suelo'),
 ('scarf','a scarf','una bufanda','🧣',20,'chewie'),
 ('sunglasses','sunglasses','gafas de sol','🕶️',25,'chewie'),
 ('hat','a hat','un sombrero','🎩',25,'chewie'),
 ('crown','a crown','una corona','👑',40,'chewie'),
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
               casa=[dict(id=i, en=a, es=b, img=('img/casa/%s.webp' % i if os.path.exists('img/casa/%s.webp' % i) else c), precio=p, sitio=s) for i, a, b, c, p, s in CASA],
               glos=glos), open('content/comun.json', 'w'), ensure_ascii=False, indent=1)
print('ok', len(glos), 'palabras')
