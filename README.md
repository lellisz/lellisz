<img src="assets/header-dark.png" alt="Felipe Lelis. Computer Engineering. Artificial Intelligence and AI Systems. Machine Learning, Astronomy and Astrophysics." width="100%">

Computer Engineering undergraduate at UNISAGRADO (Bauru, SP, Brazil), working in two directions: **AI systems engineering** and **machine learning for astronomy**. Open to internships and junior roles, remote or in the São Paulo state region.

I care about systems that can be tested: measured behavior, controlled execution and limitations stated up front.

## 001 · Scientific ML

<a href="https://github.com/lellisz/astro-triage"><img src="assets/astro-triage.svg" alt="Astro-Triage: scientific machine learning for astronomy" width="100%"></a>

### [astro-triage](https://github.com/lellisz/astro-triage) · [live site](https://astro-triage.vercel.app)

Star / galaxy / quasar classification of **Gaia DR3** sources using **SDSS** spectroscopic labels. It asks two questions: how reliable is the classification per class (purity and completeness, not just overall accuracy), and do neural networks beat LightGBM on this tabular task under a pre-registered protocol?

Calibrated LightGBM, MLP and FT-Transformer, with Gaia DSC as baseline, sky-region splits to avoid leakage and bootstrap confidence intervals.

**Status:** results are provisional until the deep learning comparison protocol is accepted.

## 002 · AI Systems

<a href="https://github.com/lellisz/incident-copilot"><img src="assets/incident-copilot.svg" alt="Incident Copilot: agentic incident response" width="100%"></a>

### [incident-copilot](https://github.com/lellisz/incident-copilot)

LangGraph agent for incident response: retrieves runbooks with hybrid RAG, investigates with read-only AWS tools, drafts a remediation plan and **stops for human approval** before executing anything.

```text
triage → retrieve → hypothesize → investigate
  → propose_remediation → human_approval → execute → postmortem
```

- **Cost-aware routing:** local Hermes 3, then Gemini Flash and Pro; Claude Sonnet on Bedrock only for the remediation plan, behind a budget cap.
- **Evidence:** 173 unit tests, 12 golden incidents across 3 eval suites, 9 ADRs, about US$ 0.85/month at rest on AWS.
- **Limits:** actions are simulated by default and the budget check is not atomic.

## Additional experiments

[rag-local-ollama-chroma](https://github.com/lellisz/rag-local-ollama-chroma): local RAG pipeline built without frameworks: Ollama and manual vector search with NumPy.

## Technical focus

| | |
| :-- | :-- |
| **ML** | LightGBM · PyTorch · probability calibration · experiment design |
| **AI** | LangGraph · LangChain · hybrid RAG · multi-agent systems · LLM APIs |
| **Backend** | Python · SQL · PostgreSQL (pgvector) · Pydantic · REST APIs · C |
| **Cloud** | AWS (Bedrock, ECS Fargate, S3, IAM, CloudWatch, Secrets Manager) · Docker · GitHub Actions |

## Research interests

Scientific machine learning · deep learning for tabular data · computational astrophysics

## Education and certifications

- **B.Sc. Computer Engineering**, UNISAGRADO (2024–2028)
- **AWS Certified AI Practitioner (AIF-C01)**, October 2026
- **Anthropic Academy:** Claude Code and Claude Platform
- **CS50:** Web Programming and Artificial Intelligence
- **GCI** (Matsuo-Iwasawa Lab, University of Tokyo): ML and AI course, in progress

## Contact

[LinkedIn](https://linkedin.com/in/felipe-lelis-752790375) · [GitHub](https://github.com/lellisz)

<sub>"Every genuine test of a theory is an attempt to falsify it." — Karl Popper</sub>
