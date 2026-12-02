<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:0F2027,50:203A43,100:2C5364&height=210&section=header&text=Keerthi%20N&fontSize=58&fontColor=FFFFFF&fontAlignY=36&desc=AI%20%26%20ML%20Engineer%20%7C%20RAG%20%7C%20LLM%20Evaluation%20%7C%20MLOps&descSize=18&descAlignY=58&animation=fadeIn" alt="Keerthi N banner" width="100%">
</p>

<p align="center">
  <a href="https://talk-to-me-nu.vercel.app/">
    <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=3000&pause=900&color=36BCF7&center=true&vCenter=true&width=620&lines=Open+to+AI+%2F+ML+internships;Building+RAG+and+retrieval+systems;Measuring+every+model+I+ship" alt="Typing intro">
  </a>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/keerthi-n-tech"><img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <a href="mailto:keerthin180205@gmail.com"><img src="https://img.shields.io/badge/Email-Say%20hello-D14836?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"></a>
  <a href="https://talk-to-me-nu.vercel.app/"><img src="https://img.shields.io/badge/Portfolio-Visit-111827?style=for-the-badge&logo=vercel&logoColor=white" alt="Portfolio"></a>
  <a href="https://github.com/keerthi-180205/resume"><img src="https://img.shields.io/badge/Resume-View-2E7D32?style=for-the-badge&logo=readthedocs&logoColor=white" alt="Resume"></a>
  <a href="https://www.youtube.com/@codingkannadiga-18"><img src="https://img.shields.io/badge/YouTube-Coding%20Kannadiga-FF0000?style=for-the-badge&logo=youtube&logoColor=white" alt="YouTube"></a>
  <a href="https://leetcode.com/u/_keerthi-spec/"><img src="https://img.shields.io/badge/LeetCode-140%20solved-FFA116?style=for-the-badge&logo=leetcode&logoColor=black" alt="LeetCode"></a>
</p>

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=keerthi-180205&style=for-the-badge&color=36BCF7&label=PROFILE+VIEWS" alt="Profile views">
</p>

---

## About

- **Now:** Edge AI Intern at ProEmbysis, Bengaluru (Aug 2026 – present). Built a CNN + OpenCV system that classifies 4 PCB board variants at 90%+ accuracy.
- **Focus:** retrieval and RAG systems, LLM evaluation, local LLMs with Ollama, and production-style ML pipelines.
- **How I work:** every project ships with a number I tested myself, and I write down what broke and how I fixed it.
- **Education:** B.E. Computer Science, Maharaja Institute of Technology, Mysore (2023 – 2027).
- **Teaching:** I explain programming and ML in Kannada and English on [Coding Kannadiga](https://www.youtube.com/@codingkannadiga-18).

---

## Featured Projects

<table>
<tr>
<td width="50%" valign="top">

### [LectureLens](https://github.com/keerthi-180205/LectureLens)
**Local RAG tutor for YouTube courses**

Answers questions about a course playlist and links each answer to the exact video moment. Runs fully local on a 4 GB GPU.

**Result:** hybrid search (vector + BM25, reciprocal rank fusion) ranked the correct lesson first on **20/20** covered test questions, vs 17/20 for vector-only and 12/20 for keyword-only.

`Python` `FastAPI` `React` `Ollama` `ChromaDB` `SQLite`

</td>
<td width="50%" valign="top">

### [TriageBot](https://github.com/keerthi-180205/triagebot)
**GitHub issue automation backend** · *in progress*

A FastAPI webhook verifies GitHub signatures and queues issue events in Redis for a separate worker.

**Built:** HMAC-SHA256 verification, idempotent processing with delivery IDs and PostgreSQL `ON CONFLICT`, GitHub App auth with cached tokens, retryable vs permanent error handling.

`Python` `FastAPI` `PostgreSQL` `Redis` `Docker` `pytest`

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [Drift-Aware MLOps Pipeline](https://github.com/keerthi-180205/vehicle-insurance-data-pipeline)
**Insurance response prediction on 381K records**

End-to-end pipeline from MongoDB to a model in AWS S3, with Evidently drift detection that triggers retraining and promotes a new model only if F1 improves.

**Result:** 0.85 ROC-AUC and 80% recall on a 95K-row test set. Found and fixed an evaluation flaw that inflated F1 to 0.93 (actual 0.42).

`Python` `scikit-learn` `Evidently` `FastAPI` `Docker` `GitHub Actions`

</td>
<td width="50%" valign="top">

### [Gurgaon Real Estate Hub](https://github.com/keerthi-180205/real-estate-integellence-system)
**Price prediction and apartment recommendations** · [Live demo](https://gurgaon-estate-hub.vercel.app/)

XGBoost price model on 3,554 listings, calibrated price ranges, six analytics views and a top-5 recommender.

**Result:** R² 0.92 on log price; location features cut cross-validated error from ₹47.8 to ₹45.8 lakh in all 10 folds; price-range coverage raised from 61% to 82%.

`Python` `XGBoost` `FastAPI` `React` `TypeScript` `Docker`

</td>
</tr>
</table>

### Also building

| Project | What it is | Status |
|---|---|---|
| [NeuroShell](https://github.com/keerthi-180205/neuroshell) | Linux-first local AI assistant on Ollama: long-term memory, RAG over personal notes, safe tool calling, local voice with faster-whisper and Piper | Active |
| [EvalLens](https://github.com/keerthi-180205/evallens) | LLM evaluation and observability service: Python SDK, golden-set eval suites, CI regression gate | In development |
| [GetLekka](https://github.com/keerthi-180205/getlekka-dost-ai) | Kannada-first WhatsApp voice assistant that helps small shops track credit and daily sales | Prototype |

---

## Tech Stack

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,java,pytorch,sklearn,fastapi,postgres,redis,mongodb,docker,githubactions,aws,react,ts,linux,git&perline=15" alt="Tech stack icons">
</p>

| Area | Tools |
|---|---|
| **LLMs & Retrieval** | RAG, hybrid search (BM25 + vectors), ChromaDB, pgvector, Ollama, structured outputs, LLM evaluation |
| **Machine Learning** | PyTorch, scikit-learn, XGBoost, OpenCV, Evidently, Pandas, NumPy |
| **Backend & Web** | FastAPI, PostgreSQL, SQLite, Redis, MongoDB, React, TypeScript |
| **DevOps & Cloud** | Docker, GitHub Actions, AWS (S3, ECR, EC2), Git, pytest |

---

## GitHub Activity

<p align="center">
  <img src="https://raw.githubusercontent.com/keerthi-180205/keerthi-180205/main/profile-summary-card-output/tokyonight/0-profile-details.svg" alt="Profile details and contribution graph" width="100%">
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/keerthi-180205/keerthi-180205/main/profile-summary-card-output/tokyonight/3-stats.svg" alt="GitHub stats" height="170">
  <img src="https://streak-stats.demolab.com?user=keerthi-180205&theme=tokyonight&hide_border=true" alt="Contribution streak" height="170">
</p>

---

<p align="center">
  <b>Open to AI / ML internships.</b> Reach me by <a href="mailto:keerthin180205@gmail.com">email</a> or on <a href="https://www.linkedin.com/in/keerthi-n-tech">LinkedIn</a>.
</p>

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:0F2027,50:203A43,100:2C5364&height=120&section=footer" alt="" width="100%">
</p>
