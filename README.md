<!-- ============ HEADER ============ -->
<p align="center">
  <img src="./header.svg" width="100%" alt="Keerthi N - AI &amp; ML Engineer | LLMs | RAG | Data Science" />
</p>

<p align="center">
  <a href="https://github.com/keerthi-180205">
    <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&pause=1000&color=36BCF7&center=true&vCenter=true&width=650&lines=I+build+AI+systems+that+solve+real+problems;Building+NeuroShell+%E2%80%94+a+Linux-first+AI+assistant;End-to-end+ML+%3A+data+%E2%86%92+model+%E2%86%92+product;AI+%26+ML+Engineer+%7C+LLMs+%E2%80%A2+RAG+%E2%80%A2+ML;Open+to+AI+%2F+ML+internships" alt="Typing SVG" />
  </a>
</p>

<p align="center">
  <a href="https://linkedin.com/in/keerthi-n-6402172b3/"><img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="https://github.com/keerthi-180205/resume/blob/main/Keerthi_N_Resume.pdf"><img src="https://img.shields.io/badge/Resume-View-2ea44f?style=for-the-badge&logo=readdotcv&logoColor=white" alt="Resume" /></a>
  <a href="https://youtube.com/@codingkannadiga"><img src="https://img.shields.io/badge/YouTube-Coding%20Kannadiga-FF0000?style=for-the-badge&logo=youtube&logoColor=white" alt="YouTube" /></a>
  <img src="https://komarev.com/ghpvc/?username=keerthi-180205&label=Profile%20views&color=36BCF7&style=for-the-badge" alt="Profile views" />
</p>

---

## 👨‍💻 About Me

```python
class Keerthi:
    role        = "AI & ML Engineer"
    building    = ["NeuroShell", "EvalLens", "TriageBot", "BoloLekka"]
    focus       = ["Artificial Intelligence", "Machine Learning", "LLMs & RAG", "System Design"]
    learning    = ["Deep Learning", "Scalable AI Systems"]
    looking_for = "AI / ML Engineering Internship"
    fun_fact    = "I prefer building from scratch over hiding behind frameworks"
```

- 🧠 I like taking an idea all the way from **raw data → model → working product**
- 💬 Ask me about **RAG, LLM evaluation, local LLMs (Ollama), pgvector, or end-to-end ML pipelines**

---

## 🚀 Featured Projects

<p align="center">
  <a href="https://github.com/keerthi-180205/neuroshell">
    <img src="https://github-readme-stats.vercel.app/api/pin/?username=keerthi-180205&repo=neuroshell&theme=tokyonight&hide_border=true" alt="NeuroShell repository" />
  </a>
  <!-- Add the EvalLens card here once the evallens repo exists on GitHub -->
</p>

### 🧠 [NeuroShell](https://github.com/keerthi-180205/neuroshell) — Linux-first personal AI assistant
> *Understand Me → Control My Computer → Help Me Accomplish My Goals*

- 💬 Conversation with **explicit long-term memory** and **RAG over personal knowledge**
- 🛠️ **Safe tool calling** and read-only Linux system awareness
- 🎙️ **Voice in & out** with faster-whisper and Piper — fully local with Ollama
- 🧩 Provider-agnostic design: **no LangChain, no framework lock-in**

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL%20%2B%20pgvector-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-000000?style=flat-square&logo=ollama&logoColor=white)
![Whisper](https://img.shields.io/badge/faster--whisper-412991?style=flat-square&logo=openai&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black)

### 🔍 EvalLens — a lens on your LLM app's quality *(🚧 in development)*
> LLM evaluation and observability service with a Python SDK, eval suites, and a CI regression gate.

- 📡 Tiny **Python SDK** logs every LLM call (prompt, response, latency, tokens, cost) to a **FastAPI** backend with API-key auth and rate limiting
- 🧪 Eval suites on a golden dataset: **retrieval hit rate@k**, **LLM-as-judge faithfulness**, and run-vs-run comparisons
- 📊 **Streamlit dashboard** for traces, eval scores and regressions
- 🚦 **GitHub Actions** gate that fails the build when scores drop

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)

### 🎫 [TriageBot](https://github.com/keerthi-180205/triagebot) — LLM agent for GitHub issue triage *(🚧 currently building)*
> An agent designed to classify new issues, retrieve relevant code, and post a labeled, helpful comment.

- 🔐 Planned: **GitHub webhooks** with HMAC signature verification and duplicate-delivery handling
- ⚙️ Planned: **Redis queue + async worker** feeding a **LangGraph** agent (classify → retrieve → decide → act)
- 🛡️ Planned: step limits, timeouts, retries and a fallback comment, with cost and latency logged for every run
- 🧪 Planned: **eval harness** on a hand-labeled issue dataset

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-1C3C3C?style=flat-square&logo=langgraph&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-FF4438?style=flat-square&logo=redis&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL%20%2B%20pgvector-4169E1?style=flat-square&logo=postgresql&logoColor=white)

---

## 🛠️ More Projects

### 🏠 Real Estate ML Platform — price prediction, NLP search & recommendations

- 📈 **Price prediction** and **market trend forecasting**
- 🔎 **Natural-language property search** and personalised recommendations
- 🤖 **LLM-powered chatbot** that answers questions over listings
- 🗺️ Scales city → state → Indian metros on a **data-agnostic architecture** (retrain, don't rewrite)

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/ML-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![Transformers](https://img.shields.io/badge/Transformers-FFD21E?style=flat-square&logo=huggingface&logoColor=black)
![LLM](https://img.shields.io/badge/LLM%20Integration-10A37F?style=flat-square&logo=openai&logoColor=white)

### 🛒 BoloLekka — WhatsApp voice assistant for small shop owners *(🚧 in progress)*

- 🗣️ Shop owners **speak in Kannada** to track credit (*lekka*), sales and reminders on WhatsApp
- 🧮 Day-end sales totals without any app to install

---

## 🧰 Tech Stack

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,java,mysql,postgres,tensorflow,linux,git,github,html,css,js&perline=11" alt="Tech stack icons" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Artificial%20Intelligence-informational?style=flat-square&color=0e75b6" alt="Artificial Intelligence" />
  <img src="https://img.shields.io/badge/Machine%20Learning-informational?style=flat-square&color=0e75b6" alt="Machine Learning" />
  <img src="https://img.shields.io/badge/Generative%20AI-informational?style=flat-square&color=0e75b6" alt="Generative AI" />
  <img src="https://img.shields.io/badge/NLP-informational?style=flat-square&color=0e75b6" alt="NLP" />
  <img src="https://img.shields.io/badge/RAG-informational?style=flat-square&color=0e75b6" alt="RAG" />
  <img src="https://img.shields.io/badge/LLMs-informational?style=flat-square&color=0e75b6" alt="LLMs" />
  <img src="https://img.shields.io/badge/Pandas-informational?style=flat-square&color=0e75b6" alt="Pandas" />
  <img src="https://img.shields.io/badge/NumPy-informational?style=flat-square&color=0e75b6" alt="NumPy" />
  <img src="https://img.shields.io/badge/LLM%20Evaluation-informational?style=flat-square&color=0e75b6" alt="LLM Evaluation" />
  <img src="https://img.shields.io/badge/MLOps-informational?style=flat-square&color=0e75b6" alt="MLOps" />
  <img src="https://img.shields.io/badge/Vector%20DBs-informational?style=flat-square&color=0e75b6" alt="Vector DBs" />
</p>

---

## 📊 GitHub Stats

<p align="center">
  <img height="165" src="https://github-readme-stats.vercel.app/api?username=keerthi-180205&show_icons=true&theme=tokyonight&hide_border=true&count_private=true" alt="GitHub stats" />
  <img height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=keerthi-180205&layout=compact&theme=tokyonight&hide_border=true&langs_count=6" alt="Top languages" />
</p>

<p align="center">
  <img src="https://streak-stats.demolab.com?user=keerthi-180205&theme=tokyonight&hide_border=true" alt="GitHub streak" />
</p>

<p align="center">
  <img width="95%" src="https://github-readme-activity-graph.vercel.app/graph?username=keerthi-180205&theme=tokyo-night&hide_border=true&area=true" alt="Contribution activity graph" />
</p>

---

## 🎯 Currently

- 🔨 Currently building **TriageBot** and **EvalLens**
- 🚢 Shipping **NeuroShell v1** to production quality
- 💼 Looking for an **AI / ML Engineering internship** — let's talk!

<p align="center">
  <i>⭐ If you find a project useful, a star helps more people discover it!</i>
</p>

<p align="center">
  <img src="./footer.svg" width="100%" alt="" />
</p>
