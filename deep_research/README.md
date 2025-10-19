# Deep Research App

A modern, agentic multi-step research automation tool, powered by OpenAI models, Gradio, and structured as a composable chain of AI agents. Ideal for deep, trustworthy, and citation-rich research — with email report delivery.

## Features

- **Multi-agent workflow**: Planner, Searcher, Writer, Fact-Checker, Citation, and Email agents collaborate to deliver high-quality research.
- **Web Interface**: Intuitive UI built with Gradio.
- **Automated Fact Checking**: All claims are checked post-synthesis for reliability.
- **Citations and Bibliography**: Generates a bibliography of all referenced material.
- **Email Delivery**: Sends research output as a nicely-formatted HTML email.
- **Completely Dockerized**: Fast uv-based Python dependency management; runs locally or in any container setup.

---

## Quickstart

### Using Docker (Recommended)

```bash
cd 2_openai/deep_research
# Build and run (change image name as needed)
docker build -t deep-research .
docker run --env SENDGRID_API_KEY=YOUR_SENDGRID_KEY -p 7860:7860 deep-research
```
Your app will be available at [http://localhost:7860](http://localhost:7860).

### Local Setup with uv

1. Ensure Python 3.11+ is installed.
2. [Install uv](https://github.com/astral-sh/uv) (if not using Docker):
    ```bash
    pip install uv
    ```
3. Install dependencies and run:
    ```bash
    cd 2_openai/deep_research
    uv pip install -r requirements.txt
    python deep_research.py
    ```

---

## Usage
- Enter a topic to research in the Gradio web UI.
- The app will:
  1. Plan and perform web searches about your topic.
  2. Synthesize a long-form, markdown research report.
  3. Fact-check all claims in the report, summarizing reliability.
  4. Extract all references and create a bibliography.
  5. Email you the markdown report as clean HTML.

### Example Output
```
# The Impact of Renewable Energy on Global Economies
... full report ...

---

# Fact Check Summary
Most claims are supported by credible sources (confidence: 0.94). See Fact Check Details below.

# Bibliography
1. International Energy Agency, ...
2. 'Global Renewable Energy Market', ...
```

---

## Environment Variables

- `SENDGRID_API_KEY`: Required. Used to send report emails.
- Edit the sender (`from_email`) and recipient (`to_email`) addresses in `email_agent.py` if needed.

---

## File Structure
- `deep_research.py`   — Entry point, Gradio UI
- `research_manager.py` — Main process and orchestration
- `{xyz}_agent.py`      — Modular AI agents for each step (Planner, Search, Writer, Fact Check, Citation, Email)

---

## Contributing
Contributions welcome! Fork, clone, and PR. Please:
- Use `uv pip install -r requirements.txt` to manage/test dependencies.
- Ensure Dockerfile and README remain up-to-date.
- Lint with your preferred tool; CI is welcome!

---

## License
MIT (or your preferred license)

---

## Contact
Created by [Your Name Here]. For questions, open an issue on GitHub or contact via email.
