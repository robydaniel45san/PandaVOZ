# Cómo colaborar

*[English below](#how-to-contribute)*

¡Gracias por venir! Me hace feliz que quieras sumar tu rama.

1. Haz un **fork** y crea tu rama: `git checkout -b mejora/lo-que-cambias`.
2. Edita `index.html`. No hay que compilar nada: ábrelo en Edge o Chrome y pruébalo.
3. Corre las pruebas (abajo).
4. Abre un **pull request** y cuenta qué cambia, cómo lo probaste y, si se ve, agrega una captura.

Para algo grande, abre antes un issue y lo conversamos.

## Reglas cortas

- **Sin claves ni datos personales** en el código, las capturas o los registros. Usa personas inventadas, como «Ana».
- **El aviso se queda.** No aceptamos cambios que escondan PandaVoz de las otras personas.
- **Nada de respuestas inventadas:** la IA solo puede usar lo que la persona escribió sobre sí misma.
- Textos claros y en español. Las traducciones de la interfaz son bienvenidas.
- Trata bien a los demás. Aquí venimos justamente porque estamos aprendiendo.

## Pruebas

Usan una voz y una IA simuladas: no gastan tu clave.

```bash
pip install playwright
playwright install chromium
python tests/prueba.py
```

---

# How to contribute

Thanks for coming! I'd be happy to see your branch here.

1. **Fork** the repository and create your branch: `git checkout -b improvement/what-you-change`.
2. Edit `index.html`. There is nothing to build: open it in Edge or Chrome and try it.
3. Run the tests (above). They use a simulated voice and AI, so they don't spend your key.
4. Open a **pull request** and say what changes and how you tested it. If it is visual, add a screenshot.

For something big, open an issue first so we can talk about it. You can write in English or Spanish.

**Short rules:** no keys or personal data; the notice to other people stays; the AI may only use what the person wrote about themselves; be kind, because we are all here to learn.
