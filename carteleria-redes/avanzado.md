# Cartelería del Club Deportivo Estoril II — modo avanzado

Complemento de `SKILL.md`. **Solo para asistentes que pueden ejecutar código
con acceso a los ficheros de esta habilidad** (Claude con ejecución de código,
Claude Code o similar) y sin un límite de uso reducido. Si no es tu caso, o
tienes dudas, ignora este fichero y sigue únicamente `SKILL.md`.

Todas las normas de `SKILL.md` siguen valiendo. Aquí solo cambia cómo se pone
el escudo y se amplían el formato, el diseño y la revisión.

## Escudo superpuesto por código

En lugar de pedir al generador que dibuje el escudo, se pega el fichero real:
`assets/escudo-estoril2-6000.png` (6000×6000, con transparencia).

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

3. Abre el resultado y comprueba que el escudo no tapa texto ni queda tapado.

Al escribir el prompt (sección 5 de `SKILL.md`), sustituye el párrafo del escudo
por:

```text
Deja la zona superior izquierda vacía y lisa (sin texto ni adornos): ahí se
superpondrá después el escudo del club. No dibujes escudos, logotipos ni aros
olímpicos.
```

## Formatos distintos del 1:1

Usa otra proporción cuando:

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

## Diseño que se lee en un móvil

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

## Revisión ampliada

Además de la lista de `SKILL.md`, abre la imagen final y comprueba:

- [ ] El título se lee con la imagen reducida al tamaño de una miniatura.
- [ ] Texto leído letra a letra: tildes, «ñ» y sin palabras inventadas.
- [ ] Título, fecha, hora, precio y escudo dentro de la zona segura.
- [ ] Un solo escudo, el real, con el realce correcto para ese fondo.

Si algo falla, corrige y regenera; aquí sí puedes iterar.
