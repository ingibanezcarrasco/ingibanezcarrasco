# Iván Ibáñez Carrasco

[Español](README.md) · [PDCAhub](https://www.pdcahub.com/index-en.html) · [Portfolio](https://www.pdcahub.com/portfolio.html) · [Contact](https://www.pdcahub.com/contact.html)

I'm a **mechatronics engineer and the founder of PDCAhub**. I've spent over 15 years working in quality and industrial automation. Today I build tools for root cause analysis, computer vision and local AI.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white) ![FastAPI](https://img.shields.io/badge/FastAPI-007C72?style=flat&logo=fastapi&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-1769BC?style=flat&logo=docker&logoColor=white) ![Linux](https://img.shields.io/badge/Linux-27384C?style=flat&logo=linux&logoColor=white)<br>
![Local AI](https://img.shields.io/badge/Local_AI-253347?style=flat&logo=ollama&logoColor=white) ![Computer Vision](https://img.shields.io/badge/Computer_Vision-3851AD?style=flat&logo=opencv&logoColor=white) ![MCP](https://img.shields.io/badge/MCP-6044AD?style=flat&logo=modelcontextprotocol&logoColor=white)<br>
![Industrial Automation](https://img.shields.io/badge/Industrial_Automation-086960?style=flat&logo=nodered&logoColor=white) ![Godot](https://img.shields.io/badge/Godot-396881?style=flat&logo=godotengine&logoColor=white) ![Blender](https://img.shields.io/badge/Blender-B54D07?style=flat&logo=blender&logoColor=white)

## Automotive quality

When a defective part gets through inspection, I start with three questions. **What caused the defect? Why did inspection miss it? What needs to change in the system to keep it from happening again?**

- **Root cause analysis.** I organize evidence around those questions and flag missing information. Teams can dictate observations in English or Spanish and revisit them at the next review.
- **Tracking findings.** I bring alerts from different plant systems into one dashboard. Each case shows the evidence, who has the authority to decide and what they decided.
- **AI-assisted audits.** I use MCP to give agents access to ISO 9001 and IATF 16949 criteria in six languages. AI suggests actions and the auditor decides whether the evidence supports closing a finding.

My PDCAhub products include a [Cp/Cpk process capability calculator](https://www.pdcahub.com/products/calc-cpk.html) and an [8D report generator](https://www.pdcahub.com/products/gen-8d.html).

## Industrial skills

| Area | Application on the shop floor |
|---|---|
| Process quality | I use control charts to analyze variation and Cp and Cpk to assess process capability. |
| Auditing | I audit processes using VDA 6.3 and follow up on ISO 9001 and IATF 16949 findings. |
| Automation | I integrate sensors, computer vision and dashboards to detect changes on the production line. |

### Try a control chart

[Download the SPC example](https://github.com/ingibanezcarrasco/ingibanezcarrasco/raw/refs/heads/main/examples/spc.html) and open `spc.html` in a browser. If you see the source, save the page as an HTML file. Adjust the diameter of part 25 and see when it crosses the limits calculated from the previous 24 parts.

The example runs offline in English and Spanish using simulated measurements. [View source](examples/spc.html) · [NIST calculation method](https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc322.htm)

## How I evaluate local AI

Can an agent find the document it needs? I tested search on my knowledge base with **28 questions**. After BGE reranked the 30 candidate passages for each query, the right document came first **25 times, up from 21**. It appeared in the top three for all 28 questions.

![Queries with the right document ranked first. Hybrid search, 21 of 28. With BGE, 25 of 28.](assets/search.svg)

I chose BGE because it matched Qwen's first-place hit rate and added less time per query with both models warmed up (0.45 s versus 1.2 s).

## Computer vision, 3D design and skateboarding

- **Object detection.** I extract video frames, label examples and train YOLO models. I compare precision, recall and mAP before exporting to ONNX.
- **Design for manufacturing.** I turn skate ramp dimensions into parts lists and cutting plans in SVG, PDF and DXF.
- **Simulation in Godot 4.** I'm building a skateboarding game and tuning how the rider and board respond to controller input throughout each trick.

I build with Python, FastAPI, JavaScript and PostgreSQL. I use Docker on Linux, Ollama for local models and Playwright for browser testing.

## GitHub activity

[![Weekly GitHub contributions and active days over the last 12 weeks, including the current week](assets/activity-en.svg)](https://github.com/ingibanezcarrasco?tab=overview)

[View achievements](https://github.com/ingibanezcarrasco?tab=achievements) · [Weekly updates](https://github.com/ingibanezcarrasco/ingibanezcarrasco/actions/workflows/activity.yml)
