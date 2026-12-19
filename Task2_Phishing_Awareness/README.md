# Task 2: Universal Phishing & Social Engineering Course

Interactive multi-topic course featuring CSS attack animations, simulated vishing voice logs with distinct tones, an interactive email inspection lab, and a scored exam with voice feedback.

## Launch the course

The interactive course will be available at [this GitHub Pages link](https://mnm-love.github.io/CodeSoft-CyberSecurity-Internship/Task2_Phishing_Awareness/) after Pages is enabled and the deployment workflow succeeds. A repository administrator must go to **Settings → Pages** and set **Build and deployment → Source** to **GitHub Actions**, then run the **Deploy static site to GitHub Pages** workflow in the Actions tab.

GitHub's file preview does not run `index.html` interactively. To run the course locally, start a server from this folder:

```bash
python3 -m http.server 8000
```

Then visit `http://localhost:8000/`.
