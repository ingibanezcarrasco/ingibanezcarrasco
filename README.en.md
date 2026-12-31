# Iván Ibáñez Carrasco

[Español](README.md) · [PDCAhub](https://www.pdcahub.com/index-en.html) · [Portfolio](https://www.pdcahub.com/portfolio.html) · [Contact](https://www.pdcahub.com/contact.html)

I'm a **mechatronics engineer and the founder of PDCAhub**. I've spent over 15 years working in quality and industrial automation. Today I build tools for root cause analysis, computer vision and local AI.

## Automotive quality

When a defective part gets through inspection, I start with three questions. **What caused the defect? Why did inspection miss it? What needs to change in the system to keep it from happening again?**

- **Root cause analysis.** I organize evidence around those questions and flag missing information. Teams can dictate observations in English or Spanish and revisit them at the next review.
- **Tracking findings.** I bring alerts from different plant systems into one dashboard. Each case shows the evidence, who has the authority to decide and what they decided.
- **AI-assisted audits.** I use MCP to give agents access to ISO 9001 and IATF 16949 criteria in six languages. AI suggests actions and the auditor decides whether the evidence supports closing a finding.

My PDCAhub products include a [Cp/Cpk process capability calculator](https://www.pdcahub.com/products/calc-cpk.html) and an [8D report generator](https://www.pdcahub.com/products/gen-8d.html).

## How I evaluate local AI

Can an agent find the document it needs? I tested search on my knowledge base with **28 questions**. After BGE reranked the 30 candidate passages for each query, the right document came first **25 times, up from 21**. It appeared in the top three for all 28 questions.

![Queries with the right document ranked first. Hybrid search, 21 of 28. With BGE, 25 of 28.](assets/search.svg)

I chose BGE because it matched Qwen's first-place hit rate and added less time per query with both models warmed up (0.45 s versus 1.2 s).

## Computer vision, 3D design and skateboarding

- **Object detection.** I extract video frames, label examples and train YOLO models. I compare precision, recall and mAP before exporting to ONNX.
- **Design for manufacturing.** I turn skate ramp dimensions into parts lists and cutting plans in SVG, PDF and DXF.
- **Simulation in Godot 4.** I'm building a skateboarding game and tuning how the rider and board respond to controller input throughout each trick.

---

I build with Python, FastAPI, JavaScript and PostgreSQL. I use Docker on Linux, Ollama for local models and Playwright for browser testing.
