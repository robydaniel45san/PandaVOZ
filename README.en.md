<h1 align="center">PandaVoz</h1>

<p align="center"><b>Understand and answer in English while you talk.</b><br>
For people who have the experience, but don't speak the language yet.</p>

<p align="center"><a href="README.md">Español</a> · <b>English</b></p>

<p align="center">
  <img src="docs/media/pandavoz-demo.gif" alt="A panda gets an interview in English, and PandaVoz shows the translation and what to answer" width="760">
</p>

## Watch the video (1 min, sound on)

https://github.com/user-attachments/assets/d5fd44e7-0b0e-425d-a0b2-7fb3f087c92f

> The videos are in Spanish with English subtitles. They are a simulated demo, with synthetic voices and sample answers.
> In high quality: [promo](docs/media/pandavoz-promo-en.mp4?raw=true) · [guide](docs/media/pandavoz-como-se-usa-en.mp4?raw=true).

## Why it exists

You get a call for an interview. You know your job, but the interview is in English and you don't speak it.

PandaVoz was born from an interview like that. It listens to your meeting tab, translates it into Spanish and suggests a short answer, with the pronunciation written the way a Spanish speaker would read it. **It doesn't speak for you: it stays with you while you learn.**

## What it does

- **Translates live** while the other person is talking.
- **Prepares one answer per question.** If they ask two in a row, the second one waits its turn.
- **Shows how it sounds:** *"I use Docker"* → "Ai ius DÓ-ker".
- **Chat mode:** if someone says they can't understand you, your answer is ready to paste.
- **Reads the shared screen** and explains it in Spanish. If it is an exercise, it does not solve it.
- **Floating window** that stays on top of the video call.
- **Practice:** hear each sentence slowly, say it, and see which word to repeat.
- **Seasons:** the toborochi, a Bolivian tree, changes for New Year, Carnival, spring and Christmas.

<p align="center"><img src="docs/media/respuesta.jpg" alt="An answer in English with the pronunciation under each sentence" width="49%"> <img src="docs/media/ventana-flotante.jpg" alt="The floating window on top of a video call" width="49%"></p>

## Getting started

You need an up-to-date Microsoft Edge or Google Chrome, on a computer. **The interface is in Spanish for now**; the button names are below.

1. Download [`index.html`](index.html) (**Download raw file** button) and double-click it. Nothing to install.
2. Connect an AI: paste your OpenAI, Groq, Gemini or Claude key and press **Probar IA** (Test AI). Each provider charges for its own usage.
3. **Give it your context:** press **Agrega tu contexto** (Add your context) and load your experience, your projects and today's meeting. Here is the [step by step](docs/CONTEXTO.md#give-pandavoz-your-context), with a [template](ejemplos/plantilla-contexto.txt) and an [example](ejemplos/contexto-ejemplo.txt).
4. Press **1. Preparar** (Prepare) and wait for "Listo" (Ready).
5. Press **2. Escuchar la llamada** (Listen to the call), tell the others, and choose the meeting tab **with its audio**.
6. Open the **3. Ventana flotante** (Floating window).

The meeting must run in a **browser tab**, not in the Teams or Zoom desktop app. It also works without a key, using your computer's voice recognition and prepared cards.

### How to use it, step by step (1:22)

https://github.com/user-attachments/assets/682e7bb9-319a-4bdf-ab16-480e14b8d83f

## How it works

```mermaid
flowchart LR
  A["Meeting tab"] -->|audio| B{"AI key?"}
  B -->|yes| C["Your provider's transcription"]
  B -->|no| D["Browser speech recognition"]
  C --> E["English text"]
  D --> E
  E --> F["Spanish translation"]
  E --> G["Question detector"]
  G --> H["Queue: one card per question"]
  I["What you wrote about yourself"] --> H
  H --> J["Short answer and pronunciation"]
  E -->|"I can't understand you"| K["Chat mode"]
  J --> L["Page and floating window"]
  K --> L
  F --> L
```

Everything lives in a single HTML file, with no server of its own. Details in [docs/ARQUITECTURA.md](docs/ARQUITECTURA.md) (in Spanish).

## Use it honestly

- **Always tell people.** Before listening, PandaVoz gives you the notice to read and asks you to confirm they agreed. If someone disagrees, don't use it.
- **It is not meant to be hidden.** We won't accept changes that make it undetectable or remove the notice.
- **Check what you say.** AI makes mistakes. If an answer is not true about you, don't say it.
- **In a technical test, ask first** whether AI tools are allowed.

## Your privacy

- There is no PandaVoz server and no analytics. Audio and text go straight from your browser to the provider you choose.
- Your key is erased when you close the tab, unless you tick "Recordar en esta PC" (Remember on this PC).
- The call record is stored only in your browser, and you can delete it at any time.
- **Never upload your key or your personal context** to a repository, an issue or a screenshot.

## Project status

This is the **first version**. Its features pass automated tests with simulated voice and AI, but it still needs testing on more computers, accents and meetings. If something fails, tell me in [Issues](https://github.com/robydaniel45san/PandaVOZ/issues).

## I'd be happy to see your branch

PandaVoz belongs to the community. Push your branch, open a pull request and let's look at it together. You don't have to be an expert: fixing one pronunciation already helps someone in their next interview.

Good first ideas:

- The interface in other languages, and pronunciation guides for Portuguese, Quechua or Guaraní speakers.
- More practice cards: sales, healthcare, customer support, travel.
- Testing with Meet, Teams and Zoom on the web.
- New seasons, and better accessibility.

The steps are in [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE). Made by Roby Duran in Santa Cruz de la Sierra, Bolivia.
