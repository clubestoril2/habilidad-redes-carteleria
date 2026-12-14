# habilidad-redes-carteleria

Habilidad (*skill*) de Claude para crear la cartelería de eventos que el Club
Deportivo Estoril II publica en redes sociales, junto con el pie de publicación.

## Qué consigue

- Carteles con poco texto: el detalle va en el pie de publicación.
- El escudo oficial del club, sin deformar, superpuesto con brillo o sombra
  según el fondo.
- Fechas con el mes en letra (nunca solo con números, como «11/12») y horas en formato 24 horas con «H» (`19:30 H`).
- Menús y ofertas con ilustraciones no fotorrealistas.
- Un único formato 1:1 compatible con Facebook, Instagram, X, WhatsApp, Telegram y Google Maps.

## Contenido

- `carteleria-redes/SKILL.md` — las instrucciones de la habilidad.
- `carteleria-redes/assets/` — escudo oficial (6000×6000 y copia de 1024×1024),
  descargado de <https://www.clubestoril2.es/el-club/imagen-de-marca/>.
- `carteleria-redes/scripts/poner_escudo.py` — superpone el escudo sobre un
  cartel (requiere Python y Pillow).

## Instalación

- **Claude (web o aplicación)**: comprime la carpeta `carteleria-redes` en un
  ZIP y súbelo en Configuración → Capacidades → Habilidades.
- **Claude Code**: copia la carpeta `carteleria-redes` en `~/.claude/skills/`
  o en `.claude/skills/` del proyecto.

## Uso

Pide el cartel con los datos del evento, por ejemplo:

> Cartel para Instagram del torneo de pádel del sábado 16 de enero a las
> 10 de la mañana, 5 € por pareja.

## Licencia

El código y los textos se distribuyen según el fichero `LICENSE`. El escudo
del Club Deportivo Estoril II es imagen de marca del club y se incluye solo
para la promoción del propio club.
