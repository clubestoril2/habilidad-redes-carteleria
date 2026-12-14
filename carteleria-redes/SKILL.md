---
name: carteleria-redes
description: Crea carteles para las publicaciones en redes sociales (Facebook, Instagram, X, WhatsApp, Telegram y Google Maps) del Club Deportivo Estoril II, junto con el pie de publicación. Úsala siempre que se pida un cartel, imagen, anuncio o publicación de un evento, torneo, fiesta, actividad, menú u oferta del club, o un prompt para generarlo con IA. Garantiza poco texto en la imagen, el escudo oficial sin deformar, fechas y horas en formato del club e ilustraciones no fotorrealistas de comida.
---

# Cartelería para redes del Club Deportivo Estoril II

Los carteles son para **publicar en redes, no para imprimir**. Se ven en un móvil,
durante uno o dos segundos, a un tamaño de pocos centímetros. Todo lo demás se
deriva de eso: el cartel capta la atención y da los datos imprescindibles; **el
detalle va en el pie de publicación**.

## Qué entregar siempre

1. **El cartel** (o, si no puedes generar imágenes, el prompt listo para pegar en
   el generador de imágenes).
2. **El pie de publicación** con todo lo que no cabe en el cartel, y su
   **versión resumida para X (Twitter)**.
3. **El texto alternativo** (una o dos frases que describan la imagen e incluyan
   qué, cuándo y dónde, para lectores de pantalla).

## Paso 1 — Reunir los datos

Antes de generar nada, ten claros: qué es, día, hora, lugar dentro del club,
precio (socios / no socios), si hay inscripción o aforo, y en qué red se publica.
Si falta el día, la hora o el precio, **pregunta**; no inventes datos.
Comprueba que el día de la semana coincide con la fecha en el calendario.

## Paso 2 — Repartir el texto: cartel o pie

En el cartel caben **como máximo cinco bloques de texto y unas 20 palabras**:

| Va en el cartel | Va en el pie de publicación |
|---|---|
| Título del evento (2-5 palabras) | Descripción, programa, quién actúa |
| Fecha y hora | Normas, edades, qué llevar |
| Precio, si es corto («Socios gratis · No socios 3 €») | Condiciones del precio, cómo pagar |
| Lugar, solo si no es obvio (p. ej. «Salón social») | Cómo inscribirse, plazos, contacto |
| Una llamada breve opcional («¡Apúntate!») | Frases de ánimo, eslóganes, hashtags, enlaces |

Reglas:

- Nada de frases descriptivas dentro de la imagen («La magia de la Navidad llega
  con un espectáculo lleno de…»). Eso es el pie.
- Sin enlaces ni códigos QR en el cartel: en una publicación no se pueden pulsar
  ni escanear desde el propio móvil.
- No repitas el nombre del club en letras: ya está en el escudo.
- Menos texto también son menos erratas: la IA se equivoca al escribir
  (ejemplo real: «espectículo»).

## Paso 3 — Fechas y horas

- **El mes va escrito en letra, y preferiblemente completo**: «Sábado 19 de
  diciembre». La forma completa es la normal; no la abrevies por sistema.
- **Abrevia el mes a tres letras («19 dic») solo en dos casos**:
  - cuando la fecha completa **no quepa** en el diseño con un tamaño legible; o
  - cuando te den la fecha **solo con números** («11/12», «11-12»). Nunca la
    copies tal cual al cartel: conviértela a mes en letra («11 dic» o «11 de
    diciembre»).
- **Por qué no valen las fechas solo con números**: «11/12» puede leerse como
  11 de diciembre, como 12 de noviembre o como «los días 11 y 12» del mes en
  curso. Con el mes en letra no hay confusión posible.
- Si una fecha numérica es ambigua y el contexto no la aclara (el día de la
  semana, la temporada, la fecha de hoy), **pregunta** antes de generar.
- Tampoco vale el día sin mes («Sábado 19» a secas).
- **Horas siempre en formato 24 horas y con una H detrás**: «19:30 H», «09:00 H».
  Nunca «7:30 pm», «7 y media» ni «19:30» sin H.
- Rangos: «de 10:00 H a 14:00 H». Varios días: «19 y 20 de diciembre»,
  «del 19 al 21 de diciembre».
- El año solo si el evento no es del año en curso.
- Precios con el símbolo detrás y espacio: «3 €».

## Paso 4 — El escudo

El escudo oficial está en `assets/`:

- `escudo-estoril2-6000.png` — original a máxima resolución (6000×6000, con
  transparencia). Es el que usa el script.
- `escudo-estoril2-1024.png` — copia ligera para adjuntar como imagen de
  referencia a un generador de imágenes.

Hay dos formas de ponerlo. Elige según lo que puedas hacer:

- **Vía A — superponerlo por código.** Si puedes ejecutar Python (Claude con
  ejecución de código, Claude Code, o cualquier asistente con intérprete de
  código y acceso al PNG). Es la más fiable: el escudo es el fichero real,
  píxel a píxel. Úsala siempre que esté disponible.
- **Vía B — integrarlo con imagen de referencia.** Si generas la imagen
  directamente y no puedes superponer nada por código (por ejemplo, ChatGPT
  generando la imagen). El modelo redibuja el escudo, así que hay que darle la
  referencia, la descripción y revisar el resultado.

### Descripción del escudo

Sirve para la vía B (va dentro del prompt) y para revisar el resultado en
ambas vías.

- **Sobre el escudo, fuera de él y tocando su borde superior, los cinco aros
  olímpicos** enlazados: fila de arriba azul, negro y rojo (de izquierda a
  derecha); fila de abajo amarillo y verde. Los aros son más anchos que el
  escudo.
- **Escudo** de fondo blanco con contorno negro grueso: borde superior recto,
  lados rectos y parte inferior curvada que termina en punta.
- **Franja roja diagonal** con bordes negros que lo cruza de la esquina
  inferior izquierda a la esquina superior derecha.
- **En el centro de la franja, una raqueta de tenis** de color granate oscuro,
  inclinada como la franja, con la cabeza hacia arriba a la derecha y el mango
  hacia abajo a la izquierda. Una sola raqueta, sin pelota.
- **Arriba a la izquierda, dos gallos** portugueses iguales, uno junto a otro
  y mirando a la izquierda: cuerpo color crema, cresta y corazones en magenta,
  base azul.
- **Abajo a la derecha, el texto** en mayúsculas negras de palo seco, en
  cuatro líneas: «CLUB» / «DEPORTIVO» / «ESTORIL» / «II».
- No hay nada más: ni lema, ni año, ni estrellas, ni balones, ni laureles.

### Vía A — superponerlo por código

1. Genera el cartel **sin escudo**, pidiendo la zona superior izquierda
   despejada (sin texto ni adornos importantes).
2. Superpón el escudo real con el script:

   ```bash
   python3 scripts/poner_escudo.py cartel.png cartel-final.png --margen-v 0.14
   python3 scripts/poner_escudo.py cartel.png cartel-final.png --esquina sup-der --ancho 0.20
   ```

   El script mide el fondo de esa zona y añade el realce adecuado: **brillo
   claro si el fondo es oscuro** (para que no se pierdan el aro negro ni el
   contorno) y **sombra oscura si el fondo es claro** (para que no se pierda el
   aro amarillo). Se puede forzar con `--realce brillo|sombra|no`.

### Vía B — integrarlo con imagen de referencia

1. **Ten el escudo adjunto.** Usa `escudo-estoril2-1024.png` (o el de 6000) como
   imagen de referencia de la generación. Si no lo tienes en la conversación,
   **pídelo antes de generar**; no dibujes el escudo de memoria ni solo a
   partir de la descripción.
2. **Incluye en el prompt** la instrucción de reproducirlo sin cambios y la
   descripción completa de arriba (plantilla en el paso 8, variante B).
3. **Pide el escudo pequeño y sobre fondo liso**: en la zona superior
   izquierda, con un ancho del 15-22 % del cartel, sin nada que lo tape ni se
   mezcle con él. Dile el realce según el fondo: halo claro alrededor si el
   fondo es oscuro; sombra suave si es claro.
4. **Revisa el resultado punto por punto** antes de entregarlo:
   - [ ] Cinco aros, enlazados, con los colores en su orden (azul, negro, rojo
         arriba; amarillo, verde abajo), encima del escudo.
   - [ ] Dos gallos, arriba a la izquierda.
   - [ ] Franja roja de abajo-izquierda a arriba-derecha, con una raqueta en
         el centro.
   - [ ] Texto «CLUB DEPORTIVO ESTORIL II» abajo a la derecha, bien escrito y
         sin palabras añadidas.
   - [ ] Sin elementos inventados y sin un segundo escudo en otra parte.
5. **Si algo falla**, regenera indicando exactamente qué corregir («faltan los
   gallos», «la raqueta no está en la franja»…), o edita solo esa zona si la
   herramienta lo permite. **Tras dos intentos fallidos**, entrega el cartel
   sin escudo, con esa zona despejada, y explica que hay que pegar el PNG
   oficial con cualquier editor (Canva, el editor del móvil…). Un cartel sin
   escudo es mejor que un cartel con el escudo mal.
6. **Avisa siempre** en la respuesta de que el escudo lo ha redibujado la IA y
   de que conviene compararlo con el original antes de publicar.

### Normas de uso del escudo (ambas vías)

No deformarlo, no recolorearlo, no recortarlo, no taparlo y dejar a su
alrededor un margen libre de al menos el ancho de un aro. Ancho recomendado:
entre el 15 % y el 22 % del ancho del cartel. Un solo escudo por cartel.

## Paso 5 — Formato según la red

El club publica el mismo cartel en **Facebook, Instagram, X (Twitter),
WhatsApp, Telegram y Google Maps** (ficha de empresa).

**Por defecto, un único cartel cuadrado 1:1 (1080×1080).** Es la proporción
más compatible con las seis: Instagram, Facebook, X, WhatsApp y Telegram lo
muestran entero, y Google Maps —que enseña las publicaciones en un marco
apaisado 4:3— solo le recorta una franja fina arriba y abajo. Un cartel
vertical pierde mucho más en Google Maps.

Para que ese único cartel funcione en todas partes:

- **Todo lo imprescindible dentro de la banda central 4:3** (1080×810, es
  decir, dejando libres 135 px arriba y abajo): título, fecha, hora, precio y
  escudo. En esas dos franjas solo va fondo o decoración.
- Nada de texto a menos de un 5 % de los bordes laterales.
- Al superponer el escudo, bájalo a la banda central con `--margen-v 0.14`.
- No generar carteles verticales altos (2:3, 9:16) para publicaciones.

**El 1:1 es el valor por defecto, no una obligación.** Usa otra proporción
cuando:

- **lo pidan**: «apaisado», «horizontal», «retrato», «vertical», «para
  historias»…; o
- **el contenido quede claramente mejor** en otra distribución, aunque no lo
  pidan. Por ejemplo: apaisado para un cuadro de emparejamientos, un horario
  con varias columnas, una foto de grupo o una panorámica de las pistas;
  retrato para una lista larga (menú, programa de fiestas por días) o una
  figura de cuerpo entero.

En ese caso elige la proporción adecuada de esta tabla y **avisa en la
respuesta** de qué proporción has usado, por qué y en qué redes se verá
recortado:

| Distribución | Proporción | Tamaño | Dónde se recorta |
|---|---|---|---|
| Apaisado | 4:3 | 1200×900 | En ninguna; es la nativa de Google Maps. En Instagram ocupa poca pantalla |
| Apaisado panorámico | 16:9 | 1920×1080 | Google Maps recorta los laterales; en Instagram queda muy pequeño |
| Retrato | 4:5 | 1080×1350 | Google Maps recorta bastante arriba y abajo |
| Historia / estado | 9:16 | 1080×1920 | Solo para historias y estados; no usar como publicación |

- No uses proporciones más extremas que estas para una publicación
  (ni más alto que 4:5 ni más ancho que 16:9).
- En retrato 4:5, lo imprescindible dentro del cuadrado central, y si es
  posible dentro de la banda central 4:3 para Google Maps.
- En apaisado, lo imprescindible dentro del cuadrado central si el cartel va
  también a Instagram, porque la cuadrícula del perfil recorta los laterales.
- En historias, deja libres unos **250 px arriba y 350 px abajo**: los tapa la
  interfaz de la aplicación. Si no hay versión 9:16, el cartel cuadrado se
  puede subir a la historia tal cual, centrado sobre un fondo de color.
- El escudo se superpone igual en cualquier proporción; `--margen-v 0.14` solo
  hace falta en el cartel cuadrado.

## Paso 6 — Diseño que se lee en un móvil

- **Una sola jerarquía**: título > fecha y hora > precio > lo demás. El título
  debe leerse con el cartel en miniatura.
- **Una idea visual**, no un collage: una ilustración o motivo principal
  relacionado con el evento, y fondo sencillo detrás del texto.
- **Contraste alto** entre texto y fondo. Si el fondo es recargado, el texto va
  sobre una banda o placa de color liso.
- **Dos tipografías como mucho**, gruesas y sencillas. Nada de letras
  caligráficas finas, contornos múltiples ni texto curvado para los datos.
- **Paleta corta**: dos o tres colores más blanco y negro. El rojo del escudo
  (#FF0000) combina bien como color de acento.
- Mismo estilo de ilustración entre carteles de una misma temporada, para que
  el perfil del club se vea coherente.

## Paso 7 — Imágenes que no nos metan en líos

- **Menús, ofertas y comida: siempre ilustración no fotorrealista** (dibujo
  plano, vectorial, acuarela, estilo cómic…). **Nunca** fotografías generadas
  de hamburguesas, platos o bebidas: el plato real no será igual al de la
  imagen y eso puede dar lugar a reclamaciones por publicidad engañosa. Lo
  mismo para premios, regalos o instalaciones: no mostrar de forma realista
  algo que luego no será así.
- **Personas**: no generar personas fotorrealistas que parezcan los artistas,
  monitores o socios reales. Usar ilustración, o una foto real con permiso.
- **Personajes y marcas de terceros**: no dibujar personajes con derechos
  (Grinch, Disney, superhéroes, mascotas de marcas) ni logotipos ajenos. Se
  puede nombrar al personaje en el pie si forma parte del espectáculo
  contratado; en la imagen, motivos genéricos (gorros, renos, regalos…).
- **Menores**: nunca imágenes realistas de niños identificables.

## Paso 8 — Escribir el prompt de la imagen

Estructura, en este orden: formato, estilo, motivo principal, textos literales
entre comillas con su jerarquía, zona reservada para el escudo y prohibiciones.

```text
Cartel para publicación en redes sociales, formato cuadrado 1:1 (1080×1080) [o la proporción elegida en el paso 5].
Estilo: ilustración plana no fotorrealista, colores [paleta], fondo sencillo.
Motivo principal: [una sola idea visual relacionada con el evento].

Texto, en español, exactamente así y sin añadir ningún otro texto:
- Título grande: «[TÍTULO]»
- Segundo nivel: «[Sábado 19 de diciembre · 19:30 H]»
- Tercer nivel: «[Socios gratis · No socios 3 €]»

Tipografía gruesa y muy legible, alto contraste con el fondo, márgenes amplios.
Todo el texto dentro de la banda horizontal central (deja sin texto el 13 %
superior y el 13 % inferior, solo con fondo o decoración).
Deja la zona superior izquierda vacía y lisa (sin texto ni adornos): ahí se
superpondrá después el escudo del club.
No dibujes escudos, logotipos, aros olímpicos, marcas, personajes conocidos,
personas fotorrealistas ni comida fotorrealista. No añadas eslóganes, enlaces,
códigos QR ni texto decorativo.
```

**Variante B** (el generador integra el escudo a partir de la imagen adjunta):
sustituye los dos últimos párrafos de la plantilla por estos.

```text
En la zona superior izquierda, sobre fondo liso, coloca el escudo del club de
la imagen adjunta, con un ancho aproximado del 18 % del cartel. Reprodúcelo
EXACTAMENTE como en la imagen adjunta: mismas formas, colores, proporciones y
texto; no lo redibujes en otro estilo, no lo simplifiques y no le añadas ni
quites nada. Debe aparecer una sola vez. Su contenido es:
- Encima del escudo, cinco aros olímpicos enlazados: arriba azul, negro y
  rojo; abajo amarillo y verde.
- Escudo blanco de contorno negro grueso, recto por arriba y acabado en punta
  por abajo.
- Franja roja diagonal con bordes negros, de la esquina inferior izquierda a
  la superior derecha, con una raqueta de tenis granate en su centro.
- Arriba a la izquierda, dos gallos portugueses color crema con cresta magenta
  y base azul.
- Abajo a la derecha, en mayúsculas negras, cuatro líneas: «CLUB»,
  «DEPORTIVO», «ESTORIL», «II».
[Fondo oscuro: rodea el escudo con un halo claro suave para que se vean el aro
negro y el contorno. / Fondo claro: añade una sombra suave para que se vea el
aro amarillo.]
No dibujes ningún otro escudo, logotipo, marca, personaje conocido, persona
fotorrealista ni comida fotorrealista. No añadas eslóganes, enlaces, códigos
QR ni texto decorativo.
```

Para menús y ofertas, añade al estilo: «la comida se representa con
ilustraciones sencillas de dibujo, nunca con aspecto de fotografía».

## Paso 9 — Los textos de la publicación

Entrega siempre dos textos: el pie completo y la versión resumida para X.

### Pie completo (Facebook, Instagram, WhatsApp, Telegram, Google Maps)

- **Primera línea**: qué, cuándo y gancho (es lo único visible antes de «más»).
- Después, en frases cortas o lista: descripción, quién actúa, precios y
  condiciones, inscripción y contacto.
- Mismas reglas de fecha y hora que en el cartel (mes en letra, «19:30 H»).
- **No incluyas la dirección del club** ni una línea de ubicación junto a la
  fecha y la hora («📍 Club Deportivo Estoril II, calle…»): la dirección ya
  está en el perfil del club en todas las redes. Indica el lugar solo si
  aporta algo: una zona concreta dentro del club («en el salón social», «pista
  3») o un evento que se celebra fuera del club.
- Si la comida aparece ilustrada, añade «Imagen ilustrativa».
- **Etiquetas**: incluye siempre **`#clubestoril2`**, con el 2 en número (no
  «#clubestorilII» ni «#clubestorildos»), y como mucho dos o tres más
  relacionadas con el evento. Emojis con moderación.

### Versión resumida para X (Twitter)

- **Máximo 280 caracteres**, contando espacios, emojis y etiquetas. Cuéntalos
  antes de entregar.
- Solo lo esencial: qué, fecha, hora y precio; un gancho breve si cabe.
- Mismas reglas: mes en letra, hora en 24 h con «H», sin dirección.
- `#clubestoril2` y, si sobra sitio, una etiqueta más.

## Paso 10 — Revisión antes de entregar

- [ ] Máximo cinco bloques de texto y unas 20 palabras en el cartel.
- [ ] Texto leído letra a letra: sin erratas, tildes y «ñ» correctas, sin
      palabras inventadas.
- [ ] Fecha con el mes en letra (ninguna solo con números) y día de la semana
      correcto; hora en 24 h con «H».
- [ ] Escudo presente una sola vez, con realce según el fondo: superpuesto por
      código (vía A) o revisado contra la descripción (vía B).
- [ ] Proporción 1:1, salvo que se haya pedido otra o el contenido la requiera (y
      en ese caso se ha avisado); datos y escudo dentro de la zona segura.
- [ ] El título se lee con la imagen reducida al tamaño de una miniatura.
- [ ] Sin comida fotorrealista, personas fotorrealistas, personajes ni marcas ajenas.
- [ ] Pie de publicación, versión para X (280 caracteres como máximo) y texto
      alternativo entregados; `#clubestoril2` en ambos textos y sin dirección
      del club.

## Ejemplo

Petición: «Cartel del espectáculo navideño de Líder Show, sábado 19 de
diciembre a las siete y media, socios gratis y no socios 3 euros. Vienen Papá
Noel, el Grinch y Rodolfo el reno».

Texto del cartel:

- «Gran Espectáculo Navideño»
- «Sábado 19 de diciembre · 19:30 H»
- «Socios gratis · No socios 3 €»

Pie de publicación:

> 🎄 ¡Gran Espectáculo Navideño el sábado 19 de diciembre a las 19:30 H!
>
> Líder Show Madrid nos trae un show lleno de música y sorpresas para toda la
> familia: nos visitará Papá Noel, tendremos al Grinch y bailaremos con Rodolfo
> el reno.
>
> 🎟️ Socios gratis · No socios 3 €
>
> #clubestoril2 #Navidad #EspectáculoNavideño

Versión para X:

> 🎄 Gran Espectáculo Navideño de Líder Show: sábado 19 de diciembre a las
> 19:30 H. Papá Noel, el Grinch y Rodolfo el reno en un show para toda la
> familia. Socios gratis · No socios 3 € #clubestoril2 #Navidad
