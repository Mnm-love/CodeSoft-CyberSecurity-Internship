# Task 2: Universal Phishing & Social Engineering Course

An interactive, browser-based course that teaches people how to recognize and respond to phishing, voice phishing (vishing), and social engineering.

## Live Demo

[**Try the interactive course here**](https://mnm-love.github.io/CodeSoft-CyberSecurity-Internship/Task2_Phishing_Awareness/)

The demo is hosted with GitHub Pages and opens the course directly in your browser.

## Highlights

- Animated overview of a typical phishing attack
- Simulated scam voice logs with two voice settings
- Spoken transcript and instructor explanation
- Interactive email inspection lab with four red flags
- Practical guidance for students, professionals, parents, and seniors
- A scored final assessment with spoken feedback

## Run Locally

```bash
python3 -m http.server 8000
```

Then open <http://localhost:8000>.

## Browser Notes

Use a modern browser that supports the Web Speech API. Available voices depend on the operating system and browser. Audio can be muted with the **Mute Voice** button.

## Files

- `index.html` - course structure and activity content
- `style.css` - layout and visual states
- `script.js` - navigation, voice playback, lab, and quiz behavior
