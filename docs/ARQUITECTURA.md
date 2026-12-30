# Cómo está hecho

Un solo archivo, `index.html`: HTML, CSS y JavaScript sin dependencias ni compilación. Lo único que carga de fuera son dos tipografías de Google Fonts.

## De la voz a la respuesta

```mermaid
sequenceDiagram
  participant R as Reunión
  participant P as PandaVoz
  participant IA as Tu proveedor de IA
  participant T as Tú
  T->>P: Escuchar la llamada
  P-->>T: Aviso para leer y confirmar
  T->>P: Ya avisé y aceptaron
  R->>P: Audio de la pestaña
  P->>IA: Voz
  IA-->>P: Texto en inglés
  P-->>T: Traducción en vivo
  P->>IA: ¿Hay una pregunta nueva?
  IA-->>P: Preguntas encontradas
  P->>IA: Respuesta para cada una
  IA-->>P: Inglés, pronunciación y significado
  P-->>T: Tarjeta en la cola
```

## Las piezas

| Pieza | Funciones | Qué hace |
|---|---|---|
| Audio | `call`, `startStt`, `watch` | Captura la pestaña, corta por pausas y avisa si no llega sonido |
| Voz en vivo | `openLive`, `sendLive`, `commitLive` | Transcripción continua de OpenAI, con una clave temporal |
| Voz de respaldo | `hear`, `listen` | Transcripción por frases (OpenAI o Groq) o reconocimiento del navegador |
| Traducción | `toSpanish`, `refine` | Traductor integrado del navegador; la IA corrige después |
| Preguntas | `analyze`, `addCard` | Saca las preguntas nuevas, evita repetidas y las numera |
| Respuestas | `solve`, `drawCard`, `nextCard` | Una respuesta por tarjeta; la que lees no cambia mientras hablan |
| Modo chat | `lost`, `setChat` | Detecta «no te entiendo» y prepara texto para pegar |
| Pantalla | `readScreen` | Envía un solo cuadro, y solo cuando lo pides |
| Ventana flotante | `openFloat`, `paint` | Document Picture-in-Picture |
| Práctica | `pairs`, `pron` | Oír y decir cada frase; guarda tus palabras difíciles |
| Escena | bloque «Temporadas» | El toborochi y el panda en un `canvas` |

## Si algo falla

```mermaid
flowchart TD
  A["Voz en vivo"] -->|falla| B["Transcripción por frases"]
  B -->|falla| C["Voz de tu PC"]
  D["Respuesta de la IA"] -->|falla| E["Un segundo intento"]
  E -->|falla| F["Tarjeta preparada más parecida"]
```
