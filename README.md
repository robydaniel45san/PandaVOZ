<h1 align="center">PandaVoz</h1>

<p align="center"><b>Entiende y responde en inglés mientras conversas.</b><br>
Para quienes tienen la experiencia, pero todavía no hablan el idioma.</p>

<p align="center"><b>Español</b> · <a href="README.en.md">English</a></p>

<p align="center">
  <img src="docs/media/pandavoz-demo.gif" alt="Un panda recibe una entrevista en inglés y PandaVoz le muestra la traducción y qué responder" width="760">
</p>

## Mira el video (1 min, con sonido)

https://github.com/user-attachments/assets/531af3b8-09f9-4c97-9815-95bb35f97438

> Los videos son una muestra simulada, con voces sintéticas y respuestas de ejemplo.
> En alta calidad: [promo](docs/media/pandavoz-promo-es.mp4?raw=true) · [guía](docs/media/pandavoz-como-se-usa-es.mp4?raw=true).

## Por qué existe

Te llaman para una entrevista. Conoces tu trabajo, pero es en inglés y tú no lo hablas.

PandaVoz nació de una entrevista así. Escucha la pestaña de tu reunión, traduce al español y te propone una respuesta corta, con su pronunciación escrita como la leería alguien que habla español. **No habla por ti: te acompaña mientras aprendes.**

## Qué hace

- **Traduce en vivo** lo que dice la otra persona, mientras habla.
- **Prepara una respuesta por cada pregunta.** Si te hacen dos seguidas, la segunda espera su turno.
- **Muestra cómo suena:** *"I use Docker"* → «Ai ius DÓ-ker».
- **Modo chat:** si alguien dice que no te entiende, deja tu respuesta lista para pegar.
- **Lee la pantalla compartida** y te la explica en español. Si es un ejercicio, no lo resuelve.
- **Ventana flotante** que se queda encima de la videollamada.
- **Práctica:** oye cada frase despacio, dila y descubre qué palabra repetir.
- **Temporadas:** el toborochi cambia con Año Nuevo, Carnaval, Primavera y Navidad.

<p align="center"><img src="docs/media/respuesta.jpg" alt="Una respuesta en inglés con la pronunciación debajo de cada frase" width="49%"> <img src="docs/media/ventana-flotante.jpg" alt="La ventana flotante encima de una videollamada" width="49%"></p>

## Cómo empezar

Necesitas Microsoft Edge o Google Chrome actualizado, en computadora.

1. Descarga [`index.html`](index.html) (botón **Download raw file**) y ábrelo con doble clic. No se instala nada.
2. Conecta una IA: pega tu clave de OpenAI, Groq, Gemini o Claude y pulsa **Probar IA**. Cada proveedor cobra su uso aparte.
3. **Dale tu contexto:** pulsa **Agrega tu contexto** y carga tu experiencia, tus proyectos y la reunión de hoy. Aquí está el [paso a paso](docs/CONTEXTO.md), con una [plantilla](ejemplos/plantilla-contexto.txt) y un [ejemplo](ejemplos/contexto-ejemplo.txt).
4. Pulsa **1. Preparar** y espera a que diga «Listo».
5. Pulsa **2. Escuchar la llamada**, avisa a los demás y elige la pestaña de la reunión **con su audio**.
6. Abre la **3. Ventana flotante**.

La reunión tiene que estar en una **pestaña del navegador**, no en la aplicación de Teams o Zoom. Sin clave también funciona, con la voz de tu PC y tarjetas preparadas.

### Cómo se usa, paso a paso (1:22)

https://github.com/user-attachments/assets/e625a6ff-2515-4343-bc8f-38fcc8192096

## Cómo funciona

```mermaid
flowchart LR
  A["Pestaña de la reunión"] -->|audio| B{"¿Hay clave de IA?"}
  B -->|"sí"| C["Transcripción de tu proveedor"]
  B -->|no| D["Voz del navegador"]
  C --> E["Texto en inglés"]
  D --> E
  E --> F["Traducción al español"]
  E --> G["Detector de preguntas"]
  G --> H["Cola: una tarjeta por pregunta"]
  I["Lo que escribiste sobre ti"] --> H
  H --> J["Respuesta corta y pronunciación"]
  E -->|"no te entiendo"| K["Modo chat"]
  J --> L["Página y ventana flotante"]
  K --> L
  F --> L
```

Todo vive en un solo archivo HTML, sin servidor propio. El detalle está en [docs/ARQUITECTURA.md](docs/ARQUITECTURA.md).

## Úsalo con honestidad

- **Avisa siempre.** Antes de escuchar, PandaVoz te da el aviso listo y te pide confirmar que aceptaron. Si alguien no está de acuerdo, no lo uses.
- **No es para esconderlo.** No aceptaremos cambios que lo hagan indetectable o que quiten el aviso.
- **Revisa lo que dices.** La IA se equivoca. Si una respuesta no es verdad sobre ti, no la digas.
- **En una prueba técnica, pregunta** antes si permiten herramientas de IA.

## Tu privacidad

- No hay servidor de PandaVoz ni estadísticas. El audio y el texto van directo de tu navegador al proveedor que elijas.
- Tu clave se borra al cerrar la pestaña, salvo que marques «Recordar en esta PC».
- El registro de la llamada se guarda solo en tu navegador, y puedes borrarlo cuando quieras.
- **Nunca subas tu clave ni tu contexto personal** a un repositorio, a un issue ni a una captura.

Más detalles en [docs/PRIVACIDAD.md](docs/PRIVACIDAD.md).

## Estado del proyecto

Es la **primera versión**. Las funciones pasan pruebas automáticas con voz e IA simuladas, pero falta probarla en más computadoras, acentos y reuniones. Si algo falla, cuéntamelo en [Issues](https://github.com/robydaniel45san/PandaVOZ/issues).

## Me haría feliz ver tu rama

PandaVoz es de la comunidad. Sube tu rama, abre un pull request y lo vemos juntos. No necesitas ser experto: corregir una pronunciación ya ayuda a alguien en su próxima entrevista.

Buenas ideas para empezar:

- Interfaz en otros idiomas, y pronunciación para quienes hablan portugués, quechua o guaraní.
- Más tarjetas de práctica: ventas, salud, atención al cliente, viajes.
- Pruebas con Meet, Teams y Zoom web.
- Nuevas temporadas, y mejor accesibilidad.

Los pasos están en [CONTRIBUTING.md](CONTRIBUTING.md).

## Licencia

[MIT](LICENSE). Hecho por Roby Duran en Santa Cruz de la Sierra, Bolivia.
