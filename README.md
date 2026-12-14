# habilidad-redes-carteleria

Habilidad (*skill*) de Claude para crear la cartelería de eventos que el Club
Deportivo Estoril II publica en redes sociales, junto con el pie de publicación.

## Qué consigue

- Carteles con poco texto: el detalle va en el pie de publicación, que se
  entrega junto con una versión resumida para X y la etiqueta `#clubestoril2`.
- El escudo del club, con brillo o sombra según el fondo: integrado a partir
  de la imagen de referencia y su descripción o, en el modo avanzado,
  superpuesto por código.
- Fechas con el mes en letra (nunca solo con números, como «11/12») y horas en formato 24 horas con «H» (`19:30 H`).
- Menús y platos del restaurante con ilustraciones no fotorrealistas (el resto
  de carteles, con estilo libre).
- Un único formato 1:1 compatible con Facebook, Instagram, X, WhatsApp, Telegram y Google Maps.

## Contenido

- `carteleria-redes/SKILL.md` — las normas, sencillas y válidas para cualquier
  asistente (ChatGPT, Claude, Gemini…): una sola imagen por petición, sin
  código ni montajes.
- `carteleria-redes/avanzado.md` — instrucciones adicionales solo para
  asistentes que pueden ejecutar código (Claude): pegan el escudo real con el
  script y revisan el resultado.
- `carteleria-redes/assets/` — escudo oficial (6000×6000 y copia de 1024×1024),
  descargado de <https://www.clubestoril2.es/el-club/imagen-de-marca/>.
- `carteleria-redes/scripts/poner_escudo.py` — superpone el escudo sobre un
  cartel (requiere Python y Pillow). Solo lo usa el modo avanzado.

## Instalación

### Claude

- **Web o aplicación**: comprime la carpeta `carteleria-redes` en un ZIP y
  súbelo en Configuración → Capacidades → Habilidades.
- **Claude Code**: copia la carpeta `carteleria-redes` en `~/.claude/skills/`
  o en `.claude/skills/` del proyecto.

### ChatGPT u otros asistentes

Solo hacen falta dos ficheros; `avanzado.md` y el script **no** se usan:

1. Pega el contenido de `carteleria-redes/SKILL.md` como instrucciones de un
   proyecto o GPT personalizado, o al principio de la conversación.
2. Adjunta `carteleria-redes/assets/escudo-estoril2-1024.png`.

El asistente genera el cartel en una sola imagen, con el escudo incluido a
partir de esa referencia. Como el escudo lo redibuja la IA, conviene
compararlo siempre con el original antes de publicar.

## Uso

Pide el cartel con los datos del evento, por ejemplo:

> Cartel para Instagram del torneo de pádel del sábado 16 de enero a las
> 10 de la mañana, 5 € por pareja.

## Licencia

El código y los textos se distribuyen según el fichero `LICENSE`. El escudo
del Club Deportivo Estoril II es imagen de marca del club y se incluye solo
para la promoción del propio club.
