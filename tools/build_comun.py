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
 'games':  ("Let's play with words!", '¡Juguemos con las palabras!'),
 'tomorrow': ("I'm sleepy! Come back tomorrow for a new lesson.", '¡Tengo sueño! Vuelve mañana para una lección nueva.'),
 'found':  ("You found it!", '¡La encontraste!'),
 'allfound': ("Wow! You found them all!", '¡Hala! ¡Las encontraste todas!'),
}
LETRAS = dict(zip('abcdefghijklmnopqrstuvwxyz', ['ay', 'bee', 'see', 'dee', 'ee', 'eff', 'gee', 'aitch', 'eye', 'jay', 'kay', 'el', 'em', 'en', 'oh', 'pee', 'cue', 'ar', 'ess', 'tee', 'you', 'vee', 'double you', 'ex', 'why', 'zed']))
for _c, _f in LETRAS.items(): UI['l_' + _c] = (_f, _c.upper())   # letras deletreadas (gusanito): escritas como se dicen, si no la voz dice «capital A»
# id, en, es, emoji, precio (0 = tesoro), tipo (obj|ropa), ancho (% jaula), x, y (pie, %), categoría, cuelga (de los barrotes)
CASA = [
 # Home
 ('house','a little house','una casita','🏠',15,'obj',22,22,78,'home',0),
 ('wheel','a wheel','una rueda','🛞',12,'obj',24,50,74,'home',0),
 ('ladder','a ladder','una escalera','🪜',12,'obj',12,32,70,'home',0),
 ('bottle','a water bottle','un bebedero','🍼',8,'obj',7,88,52,'home',1),
 ('log','a log tunnel','un túnel de tronco','🪵',14,'obj',18,30,88,'home',0),
 ('bridge','a bridge','un puente','🌈',16,'obj',18,66,88,'home',0),
 ('nest','a cosy bed','una camita','🛏️',18,'obj',15,80,80,'home',0),
 ('hammock','a hammock','una hamaca','🏖️',20,'obj',18,62,70,'home',0),
 ('mushroom','a mushroom house','una casita seta','🍄',25,'obj',16,14,78,'home',0),
 ('coconut','a coconut house','una casita de coco','🥥',20,'obj',14,84,86,'home',0),
 ('box','a cardboard box','una caja de cartón','📦',10,'obj',15,40,80,'home',0),
 ('bookshelf','a bookshelf','una estantería','📚',22,'obj',14,10,70,'home',0),
 ('rug','a rug','una alfombra','🟣',12,'obj',22,50,92,'home',0),
 # Food (unidad 2)
 ('bowl','a bowl of seeds','un cuenco de pipas','🥣',8,'obj',10,78,84,'food',0),
 ('apple','an apple','una manzana','🍎',5,'obj',7,20,92,'food',0),
 ('carrot','a carrot','una zanahoria','🥕',5,'obj',8,30,92,'food',0),
 ('strawberry','a strawberry','una fresa','🍓',6,'obj',6,40,92,'food',0),
 ('broccoli','some broccoli','un poco de brócoli','🥦',5,'obj',7,50,92,'food',0),
 ('cucumber','a cucumber','un pepino','🥒',5,'obj',6,60,92,'food',0),
 ('blueberries','some blueberries','unos arándanos','🫐',6,'obj',6,70,92,'food',0),
 ('banana','a banana','un plátano','🍌',5,'obj',6,80,92,'food',0),
 ('oats','some oats','unos copos de avena','🥣',6,'obj',8,90,92,'food',0),
 ('sunflower_head','a big sunflower','un girasol grande','🌻',10,'obj',10,12,90,'food',0),
 ('gusanitos','a bowl of gusanitos','un cuenco de gusanitos','🐛',12,'obj',10,66,90,'food',0),
 # Toys
 ('ball','a ball','una pelota','⚽',10,'obj',7,40,88,'toys',0),
 ('book','a book','un libro','📖',12,'obj',8,62,88,'toys',0),
 ('seesaw','a seesaw','un balancín','🎠',18,'obj',16,30,86,'toys',0),
 ('slide','a slide','un tobogán','🛝',22,'obj',16,70,82,'toys',0),
 ('swing','a swing','un columpio','🎡',22,'obj',16,50,80,'toys',0),
 ('tube_maze','a tube maze','un laberinto de tubos','🌀',28,'obj',20,40,86,'toys',0),
 ('piano','a piano','un piano','🎹',24,'obj',13,20,84,'toys',0),
 ('guitar','a guitar','una guitarra','🎸',20,'obj',9,86,84,'toys',0),
 ('easel','an easel','un caballete','🎨',18,'obj',11,64,80,'toys',0),
 ('teddy','a teddy bear','un osito de peluche','🧸',16,'obj',10,76,88,'toys',0),
 ('tent','a tent','una tienda de campaña','⛺',26,'obj',18,24,82,'toys',0),
 # Deco
 ('flower','a sunflower','un girasol','🌻',6,'obj',9,14,80,'deco',0),
 ('hanging_plant','a hanging plant','una planta colgante','🪴',12,'obj',12,18,40,'deco',1),
 ('fairy_lights','fairy lights','unas lucecitas','💡',14,'obj',30,50,22,'deco',1),
 ('cactus','a cactus','un cactus','🌵',8,'obj',8,92,80,'deco',0),
 ('lamp','a lamp','una lámpara','🛋️',12,'obj',9,8,80,'deco',0),
 ('picture','a picture','un cuadro','🖼️',10,'obj',10,30,38,'deco',1),
 ('stones','some stones','unas piedras','🪨',8,'obj',10,58,90,'deco',0),
 ('fountain','a fountain','una fuente','⛲',20,'obj',13,72,86,'deco',0),
 ('garland','some flags','unos banderines','🎏',10,'obj',30,50,30,'deco',1),
 ('cushion','a cushion','un cojín','💗',10,'obj',10,44,90,'deco',0),
 # Clothes
 ('scarf','a scarf','una bufanda','🧣',20,'ropa',0,0,0,'clothes',0),
 ('sunglasses','sunglasses','gafas de sol','🕶️',25,'ropa',0,0,0,'clothes',0),
 ('hat','a hat','un sombrero','🎩',25,'ropa',0,0,0,'clothes',0),
 ('crown','a crown','una corona','👑',40,'ropa',0,0,0,'clothes',0),
 ('bow_tie','a bow tie','una pajarita','🎀',18,'ropa',0,0,0,'clothes',0),
 ('flower_crown','a flower crown','una corona de flores','🌼',22,'ropa',0,0,0,'clothes',0),
 ('beanie','a beanie','un gorro de lana','🧶',20,'ropa',0,0,0,'clothes',0),
 ('headphones','headphones','unos auriculares','🎧',24,'ropa',0,0,0,'clothes',0),
 ('backpack','a backpack','una mochila','🎒',20,'ropa',0,0,0,'clothes',0),
 # Treasures: solo salen del cofre semanal
 ('golden_wheel','a golden wheel','una rueda dorada','✨',0,'obj',24,70,74,'treasures',0),
 ('castle','a castle','un castillo','🏰',0,'obj',26,30,76,'treasures',0),
 ('rocket','a rocket','un cohete','🚀',0,'obj',15,84,74,'treasures',0),
 ('balloon','a hot-air balloon','un globo aerostático','🎈',0,'obj',15,62,46,'treasures',1),
 ('treehouse','a treehouse','una casa del árbol','🌳',0,'obj',24,18,62,'treasures',0),
 ('pirate_ship','a pirate ship','un barco pirata','⛵',0,'obj',24,56,86,'treasures',0),
 ('pirate_hat','a pirate hat','un sombrero pirata','🏴‍☠️',0,'ropa',0,0,0,'treasures',0),
 ('wizard_hat','a wizard hat','un sombrero de mago','🧙',0,'ropa',0,0,0,'treasures',0),
 ('cape','a superhero cape','una capa de superhéroe','🦸',0,'ropa',0,0,0,'treasures',0),
 # Cages: jaulas enteras (fondo). La básica es gratis; el precio NO se multiplica.
 ('cage_basic','a lovely cage','una jaula bonita','🏠',-1,'jaula',0,0,0,'cages',0),
 ('cage_castle','a castle cage','una jaula castillo','🏰',300,'jaula',0,0,0,'cages',0),
 ('cage_garden','a garden cage','una jaula jardín','🌷',450,'jaula',0,0,0,'cages',0),
 ('cage_space','a space cage','una jaula espacial','🚀',600,'jaula',0,0,0,'cages',0),
 ('cage_pirate','a pirate ship cage','una jaula barco pirata','🏴‍☠️',800,'jaula',0,0,0,'cages',0),
 ('cage_magic','a magic school cage','una jaula colegio de magia','🪄',600,'jaula',0,0,0,'cages',0),
 ('cage_candy','a candy cage','una jaula de chuches','🍭',800,'jaula',0,0,0,'cages',0),
 # Chewie's house: un espacio nuevo (por dentro de su casita). Se compra la casa y luego sus muebles.
 ('chewie_house',"Chewie's house",'la casa de Chewie','🏡',700,'espacio',0,0,0,'house',0),
 ('cosy_bed','a cosy bed','una cama calentita','🛏️',30,'obj',30,22,74,'house',0),
 ('sofa','a sofa','un sofá','🛋️',30,'obj',30,52,76,'house',0),
 ('armchair','an armchair','un sillón','💺',20,'obj',18,80,76,'house',0),
 ('big_rug','a big rug','una alfombra grande','🟪',12,'obj',34,50,90,'house',0),
 ('floor_lamp','a lamp','una lámpara','💡',12,'obj',10,92,62,'house',0),
 ('tall_bookcase','a bookcase','una librería','📚',25,'obj',20,10,58,'house',0),
 ('fireplace','a fireplace','una chimenea','🔥',40,'obj',26,50,58,'house',0),
 ('kitchen_table','a table','una mesa','🪵',20,'obj',22,70,80,'house',0),
 ('chair','a chair','una silla','🪑',8,'obj',10,84,80,'house',0),
 ('fridge','a fridge','una nevera','🧊',30,'obj',16,8,66,'house',0),
 ('cooker','a cooker','una cocina','🍳',30,'obj',18,24,70,'house',0),
 ('bathtub','a bath','una bañera','🛁',35,'obj',26,40,80,'house',0),
 ('wardrobe','a wardrobe','un armario','🚪',30,'obj',18,90,62,'house',0),
 ('desk','a desk','un escritorio','🖥️',25,'obj',22,62,72,'house',0),
 ('wall_clock','a clock','un reloj','🕰️',10,'obj',10,30,22,'house',1),
 ('window','a window','una ventana','🪟',15,'obj',18,70,26,'house',1),
 ('tv','a TV','una tele','📺',35,'obj',18,46,60,'house',0),
 ('seed_jar','a jar of seeds','un tarro de pipas','🫙',8,'obj',8,30,82,'house',0),
]
# Economía: las cosas se ganan con esfuerzo (≈ 13 pipas por lección nueva, 1 lección nueva al día)
PRECIO_X = 4
def precio(p, t):
    if t in ('jaula', 'espacio'): return max(p, 0)
    return 0 if p == 0 else int(round(p * PRECIO_X / 5.0)) * 5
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
january=enero;february=febrero;march=marzo;april=abril;may=mayo;june=junio;july=julio;august=agosto;september=septiembre;october=octubre;november=noviembre;december=diciembre;
month=mes;birthday=cumpleaños;born=nació;year=año;happy=feliz/contento;there=allí/hay;many=muchos;when=cuándo;was=era/estaba;in=en;
baker's=panadería;butcher's=carnicería;greengrocer's=frutería;fishmonger's=pescadería;newsagent's=quiosco;hairdresser's=peluquería;shop=tienda;toy=juguete;supermarket=supermercado;gym=gimnasio;petrol=gasolina;station=estación;
buy=comprar;buys=compra;can=poder;can't=no poder;bread=pan;sausages=salchichas;apples=manzanas;fish=pescado;teddy=osito;bear=oso;comic=cómic;yes=sí;no=no;
flour=harina;eggs=huevos;milk=leche;sugar=azúcar;butter=mantequilla;chocolate=chocolate;strawberries=fresas;candles=velas;cake=tarta;need=necesitar;true=verdadero;false=falso;
go=ir;goes=va;straight=recto;turn=gira;turns=gira;left=izquierda;right=derecha;excuse=perdona;next=al lado;front=delante;of=de;first=primero;then=luego;closed=cerrado;present=regalo;makes=hace;very=muy;wants=quiere;oh=oh;
feel=sentir;sad=triste;angry=enfadado;scared=con miedo;ill=enfermo;smiling=sonriendo;crying=llorando;stamping=dando pisotones;feet=pies;shivering=tiritando;sneezing=estornudando;yawning=bostezando;
two=dos;three=tres;four=cuatro;five=cinco;six=seis;seven=siete;eight=ocho;nine=nueve;ten=diez;eleven=once;twelve=doce;at=en;home=casa;eight=ocho'''
glos = {}
for par in G.replace('\n', '').split(';'):
    if '=' in par: k, v = par.split('=', 1); glos[k.strip()] = v.strip()
json.dump(dict(ui={k: dict(en=a, es=b) for k, (a, b) in UI.items()},
               casa=[dict(id=i, en=a, es=b, img=('img/casa/%s.webp' % i if os.path.exists('img/casa/%s.webp' % i) else c), precio=precio(p, t), tipo=t,
            ancho=w, x=x, y=y, cat=cat, cuelga=bool(cu) or None, tesoro=(p == 0) or None,
            fondo=('img/casa/%s_fondo.webp' % i if t in ('jaula', 'espacio') else None)) for i, a, b, c, p, t, w, x, y, cat, cu in CASA
      if (t != 'jaula' or i == 'cage_basic' or os.path.exists('img/casa/%s_fondo.webp' % i))
      and (cat != 'house' or os.path.exists('img/casa/chewie_house_fondo.webp'))],
               glos=glos), open('content/comun.json', 'w'), ensure_ascii=False, indent=1)
print('ok', len(glos), 'palabras')
