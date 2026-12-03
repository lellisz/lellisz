<img src="assets/header-v2.svg" alt="Felipe Lelis. Computer Engineering. Artificial Intelligence and AI Systems. Machine Learning, Astronomy and Astrophysics." width="100%">

<img src="assets/panel-about.svg" alt="About. I build AI systems you can verify: agents that stop for human approval before acting, and machine learning for astronomy tested under a pre-registered protocol. Third-year Computer Engineering at UNISAGRADO, AWS Certified AI Practitioner. Open to internships and junior roles, remote or in the São Paulo state region." width="100%">

<br>

<img src="assets/panel-skills.svg" alt="Skills. Machine learning: LightGBM, PyTorch, probability calibration, experiment design. AI systems: LangGraph, LangChain, hybrid RAG, multi-agent systems, LLM APIs. Backend: Python, SQL, PostgreSQL with pgvector, Pydantic, REST APIs, C. Cloud: AWS Bedrock, ECS Fargate, S3, IAM, CloudWatch, Secrets Manager, Docker, GitHub Actions." width="100%">

<br>

<a href="https://github.com/lellisz/astro-triage"><img src="assets/astro-triage-v2.svg" alt="Astro-Triage: scientific machine learning for astronomy" width="100%"></a>

**[Repository](https://github.com/lellisz/astro-triage)** · **[Live site](https://astro-triage.vercel.app)**

How reliable is star / galaxy / quasar classification on **Gaia DR3**, class by class, and do neural networks beat LightGBM under a pre-registered protocol? Results are still provisional.

<details>
<summary>Method</summary>

- SDSS spectroscopic labels; sky-region splits to avoid leakage.
- Calibrated LightGBM, MLP and FT-Transformer, with Gaia DSC as baseline.
- Per-class purity and completeness, with bootstrap confidence intervals.

</details>

<br>

<a href="https://github.com/lellisz/incident-copilot"><img src="assets/incident-copilot-v2.svg" alt="Incident Copilot: agentic incident response" width="100%"></a>

**[Repository](https://github.com/lellisz/incident-copilot)**

A LangGraph agent that investigates incidents with read-only AWS tools, drafts a remediation plan and **stops for human approval** before executing anything.

<details>
<summary>Architecture, evidence and limits</summary>

```text
triage → retrieve → hypothesize → investigate
  → propose_remediation → human_approval → execute → postmortem
```

- **Cost-aware routing:** local Hermes 3, then Gemini Flash and Pro; Claude Sonnet on Bedrock only for the remediation plan, behind a budget cap.
- **Evidence:** 173 unit tests, 12 golden incidents across 3 eval suites, 9 ADRs, about US$ 0.85/month at rest on AWS.
- **Limits:** actions are simulated by default and the budget check is not atomic.

</details>

<br>

<img src="assets/panel-background.svg" alt="Background. B.Sc. Computer Engineering, UNISAGRADO, 2024 to 2028, currently third year. AWS Certified AI Practitioner AIF-C01, October 2026. Anthropic Academy: Claude Code and Claude Platform. CS50: Web and AI. In progress: GCI, Matsuo-Iwasawa Lab, University of Tokyo. Research interests: scientific ML, deep learning for tabular data, computational astrophysics." width="100%">

<details>
<summary>Plain-text version</summary>

I build **AI systems you can verify**: agents that stop for human approval before acting, and **machine learning for astronomy** tested under a pre-registered protocol.

Third-year Computer Engineering at UNISAGRADO · AWS Certified AI Practitioner<br>
**Open to internships and junior roles**, remote or in the São Paulo state region.

**ML** — LightGBM · PyTorch · probability calibration · experiment design<br>
**AI** — LangGraph · LangChain · hybrid RAG · multi-agent systems · LLM APIs<br>
**Backend** — Python · SQL · PostgreSQL (pgvector) · Pydantic · REST APIs · C<br>
**Cloud** — AWS (Bedrock, ECS Fargate, S3, IAM, CloudWatch, Secrets Manager) · Docker · GitHub Actions

**B.Sc. Computer Engineering**, UNISAGRADO (2024–2028)<br>
**AWS Certified AI Practitioner (AIF-C01)** · Anthropic Academy (Claude Code, Claude Platform) · CS50 (Web, AI)<br>
**In progress:** GCI, Matsuo-Iwasawa Lab, University of Tokyo<br>
**Research interests:** scientific ML · deep learning for tabular data · computational astrophysics

</details>

<img src="assets/contribution-sky.svg" alt="Contribution sky: each star is a day, brighter stars mean more public contributions" width="100%">

Also: [local RAG without frameworks](https://github.com/lellisz/rag-local-ollama-chroma), built with Ollama and NumPy.

---

<p align="center">
<a href="https://linkedin.com/in/felipe-lelis-752790375">LinkedIn</a><br>
<sub><i>"Every genuine test of a theory is an attempt to falsify it."</i> — Karl Popper</sub>
</p>
