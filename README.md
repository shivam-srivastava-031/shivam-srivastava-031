# Shivam Kumar Srivastava

**Python backend developer. I build APIs, workflow engines and LLM tools, and I measure whether they work.**

[Portfolio](https://shivam-personal-portfolio.vercel.app) · [LinkedIn](https://www.linkedin.com/in/shivam-kumar-srivastava-675893211/) · [Email](mailto:shivamsrivastava1307@gmail.com) · Lucknow, India

- **Now:** Software Developer Intern at Gravityer, building Django REST APIs and Google Ads API integrations (OAuth 2.0, campaign workflows, lead sync)
- **Founder:** ListenInn Foundation, a mental-health NGO. I also built its website.
- **Education:** B.Tech in Computer Science, BBD Engineering College, Lucknow (2022–2026)
- **Looking for:** software development and data analytics roles. [Email me](mailto:shivamsrivastava1307@gmail.com).

## Projects

### [Django Docs RAG](https://github.com/shivam-srivastava-031/django-docs-rag)

Answers questions about the Django 5.2 docs, cites its sources, and refuses when the docs don't cover the question. I picked the retriever by testing each one on 140 questions:

| Retriever | Right passage in top 5 | Median latency (CPU) |
|---|---|---|
| BM25 | 86% | 17 ms |
| Dense (bge-small) | 90% | 25 ms |
| **Hybrid (default)** | **94%** | 44 ms |

`Python` `FastAPI` `Gemini API` · [Full results](https://github.com/shivam-srivastava-031/django-docs-rag/blob/main/evals/results/retrieval.md)

### [Workflow Automation System](https://github.com/shivam-srivastava-031/Workflow-Automation-System)

A self-hosted workflow engine in the style of Zapier and n8n. You draw a workflow on a canvas or describe it in plain English, and each step runs as a Celery task with retries, cron and webhook triggers, and live status over WebSockets.

`Python` `FastAPI` `Celery` `Redis` `PostgreSQL` `React` `TypeScript` `Docker`

### [ListenInn Foundation website](https://listeninnfoundation.vercel.app)

<a href="https://listeninnfoundation.vercel.app"><img src="assets/listeninn.jpg" width="600" alt="Home page of the ListenInn Foundation website" /></a>

The live site for the NGO. Its Gemini assistant answers only questions about the foundation, and staff can update the counseling page without a code change.

`React` `TypeScript` `Supabase` `Gemini API` `Vercel`

### [AI World](https://github.com/shivam-srivastava-031/Dev-AI_world)

A reproducible multi-agent simulation. Agents propose claims about their world, and a claim only counts as knowledge once it passes statistical tests. Agents follow scripted or random policies for now; LLM-driven agents aren't built yet.

`Python` `NumPy` `SciPy` `pytest`

### More projects

- **[LinkedIn Post Bot](https://github.com/shivam-srivastava-031/Telegram_linkedin_post):** a Telegram bot that drafts a post and a matching graphic with Gemini, checks the graphic's layout in headless Chromium, and sends broken ones back for repair.
- **[PixelPaw](https://github.com/shivam-srivastava-031/PixelPaw):** a YouTube bot that replies to comments, runs live chat and shows OBS alerts, in the viewer's language.
- **[Dev-audio](https://github.com/shivam-srivastava-031/Dev-audio):** turns text, PDFs and scanned pages into speech with EasyOCR and Kokoro-82M. [Try it](https://shivam-srivastava-031.github.io/Dev-audio/).
- **[Emotion Detection](https://github.com/shivam-srivastava-031/Dev-Emotion-Detection):** labels text with one of seven emotions using DistilRoBERTa and charts how they change over time.
- **[Local LLM Stack](https://github.com/shivam-srivastava-031/Dev-Local_Llm):** a local assistant on Ollama and Open WebUI with hybrid-search RAG. Models were chosen by benchmark.
- **[Waste Classifier](https://github.com/shivam-srivastava-031/Dev-waste_classifier):** a TensorFlow CNN that sorts waste photos into four classes, with 89.1% validation accuracy.
- **[Disposable Mail Generator](https://github.com/shivam-srivastava-031/Dev-disposable-mail-generator):** temporary email addresses, built with React and TypeScript. [Try it](https://disposable-mail-generator.vercel.app).

## Stack

- **Languages:** Python, TypeScript, JavaScript, SQL
- **Backend:** Django, FastAPI, Celery, Redis, PostgreSQL
- **Frontend:** React, Tailwind CSS
- **AI/ML:** Gemini API, Claude API, Ollama, Hugging Face Transformers, TensorFlow
- **Tools:** Docker, pytest, Playwright, GitHub Actions

---

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/shivam-srivastava-031/shivam-srivastava-031/output/github-snake-dark.svg" />
  <img alt="Snake animation of my GitHub contributions" src="https://raw.githubusercontent.com/shivam-srivastava-031/shivam-srivastava-031/output/github-snake.svg" width="100%" />
</picture>

[LeetCode](https://leetcode.com/u/shivam-srivastava-031/) · [GeeksforGeeks](https://www.geeksforgeeks.org/user/shivam-srivastava-031/) · [HackerRank](https://www.hackerrank.com/profile/shivam_srivast31) · [X](https://x.com/ShivamS03097745)
