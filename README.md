# LLM Benchmark for Medical Report Quality Control

Benchmarks 13 local and cloud large language models on radiology report quality control (QC):
given a report, the model must find errors such as left/right mix-ups, size mismatches and
findings missing from the impression.
A task completed during my internship at Huiying Medical Technology (2026).

![Model performance comparison](results/model_performance_comparison.jpg)

## Overview
- **Models:** 13 LLMs across three access methods:
  - **Local** (Ollama on a GPU server): qwen3:32b, gemma3:27b, gemma4:31b, deepseek-r1:32b/70b,
    glm-4.7-flash (q4 and q8 quantization), baichuan-M2 (medical-domain model)
  - **Cloud API:** qwen-plus, gpt-4o, gemini-3.5-flash
  - **Web chat:** gpt-5.5, gemini-3.1-pro-preview
- **Why local models matter:** hospitals often can't send patient data to the cloud, so
  locally deployable models are important for data security
- **Test set:** 10 radiology reports: 5 with deliberately inserted errors, and 5 whose errors were
  identified by a radiology expert, as the ground truth
- **Runs:** each model ran 3 times per report (30 runs per model); all metrics are averages

## Evaluation
Each model's output was scored by hand against the answer key for each report:
- **Precision** = correctly flagged errors ÷ all items the model flagged
- **Recall** = correctly flagged errors ÷ all errors in the report
- **Redundancy** = filler or off-instruction or repeated items ÷ all items output
- **Time** = average response time per report

## Results
| Model | Access | Precision (%) | Recall (%) | Time (s) | Redundancy (%) |
|---|---|---|---|---|---|
| gemini-3.1-pro-preview | Web chat | 92.91 | **82.61** | 20.84 | 1.50 |
| gpt-5.5 | Web chat | 95.55 | 79.17 | 11.12 | 3.31 |
| gemini-3.5-flash | Cloud API | 99.33 | 76.67 | 10.37 | 0.67 |
| gemma4:31b | Local | 97.50 | 76.00 | 35.39 | 2.50 |
| qwen-plus | Cloud API | 66.63 | 70.89 | 16.74 | 9.67 |
| glm-4.7-flash:q4_K_M | Local | 97.50 | 70.67 | 43.80 | 0 |
| baichuan-M2 | Local | 93.33 | 69.83 | 78.43 | 0 |
| gpt-4o | Cloud API | 81.07 | 66.39 | 7.84 | 1.92 |
| qwen3:32b | Local | 79.48 | 66.28 | 34.16 | 5.67 |
| glm-4.7-flash:q8_0 | Local | **100.00** | 63.33 | 51.74 | 0 |
| deepseek-r1:32b | Local | 84.36 | 53.94 | 12.77 | 2.08 |
| gemma3:27b | Local | 67.37 | 52.00 | **5.03** | 3.87 |
| deepseek-r1:70b | Local | 79.50 | 43.50 | 25.68 | 1.11 |

**Takeaways:**
- **Best overall:** gemini-3.1-pro-preview found the most errors (82.6% recall); gemini-3.5-flash
  was almost never wrong (99.3% precision) and fast.
- **Best local model:** gemma4:31b (97.5% precision, 76% recall) came close to the top cloud
  models, which makes it a realistic option for hospitals that need offline deployment.
- **Missing errors is the main weakness:** most strong models rarely flag false problems
  (high precision), but they still miss 20–35% of the real errors.
- **Quantization:** glm-4.7-flash at q8 was slightly more precise but found fewer errors and ran
  slower than q4.
- **Bigger or specialised isn't always better:** deepseek-r1:70b had the lowest recall, and
  medical-domain baichuan-M2 didn't beat general models while being the slowest.

**Limitations:** small test set (10 reports), half errors inserted by hand, and outputs scored by hand by one person.
The results show trends, not definitive rankings.

## Repository structure
```
src/
  localModel.py               # local models via the Ollama API
  cloudModel.py               # cloud models via OpenAI-compatible APIs (GitHub Models, Qwen)
  cloudModel_gemini.py        # Gemini via the Google GenAI SDK
  cloudModel_gpt.py           # GPT via the OpenAI SDK
  testResult_scatterplot2.py  # results chart
data/
  sample_report.txt           # fictional sample report with prompt (4 inserted errors)
results/
  model_performance_comparison.jpg
```

**Sample answer key** for `data/sample_report.txt`: (1) nodule size 9 mm vs 14 mm,
(2) right vs left upper lobe, (3) uterus mentioned for a male patient,
(4) pleural effusion missing from the impression.

## Not included in this repository
The original QC prompt and test reports are not included, because they contain internal
company material and patient report text. `data/sample_report.txt` is a fictional replacement.

## Disclaimer
This benchmark was carried out as part of my internship work. It is not a clinical tool, and LLM
output must not be used for medical decisions without review by a qualified professional.
