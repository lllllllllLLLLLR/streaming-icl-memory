# Can Language Models Learn from Earlier Feedback?

On a **92-example stream**, Self-StreamICL improved Qwen2.5-0.5B from 9 to 12 correct answers compared with fixed few-shot prompting. For Qwen2.5-1.5B the count fell from 28 to 26. The [run summary](results/summary_qwen_streambench.csv) shows why the choice of model matters when evaluating memory. This small experiment accompanies a benchmark review at Université Paris-Saclay.

[Compare the runs](results/summary_qwen_streambench.csv) · [Project index](https://github.com/lllllllllLLLLLR/lllllllllLLLLLR#projects-by-research-area) · October 2026 GitHub archive

![Cumulative accuracy and memory size along the same 92-example stream. The direction of the accuracy change depends on model size.](docs/figures/memory.png)

_Cumulative accuracy and memory size along the same 92-example stream. The direction of the accuracy change depends on model size._ [Notebook · cell 15](StreamBench_Self_StreamICL_M1.ipynb)

## What to check

The larger model lost two correct answers. A useful control would randomize the retrieved examples while holding prompt length constant. Stream order may also affect the outcome.

Compare the correct-answer counts in the linked CSV before starting any model runs. Use the same stream order for both baselines.

## What’s inside

- **Systematic benchmark review** (`methodology.md`, `benchmark_anatomy_analysis.md`, `continual_learning_agent_benchmarks.md`) — PRISMA-inspired review of benchmarks (StreamBench, LifelongAgentBench, SWE-Bench-CL, MemoryBench, TRACE, and more), covering RQ1–RQ5: inventory, construction, measurement, validity, comparability.
- **StreamBench self-streaming ICL experiment** (`StreamBench_Self_StreamICL_M1.ipynb`) — runs StreamBench-style self-stream in-context learning with real results.
- **Reproducible notebook generation** — `build_real_streambench_notebook.py` / `build_streambench_notebook.py` build the experiment notebook; `execute_notebook_inprocess.py` executes it in-process.
- **Results** — `results/` contains real run outputs (`results_qwen_streambench.csv`, `summary_qwen_streambench.csv`).
- **References** — `references.bib`.

## Verify the results offline

Run `python3 verify_results.py` to check all 552 feedback records against the six summary rows using only the Python standard library.

## Quick start

```bash
pip install jupyter nbformat pandas
jupyter notebook StreamBench_Self_StreamICL_M1.ipynb
```

## Layout

```
├── StreamBench_Self_StreamICL_M1.ipynb   # main experiment notebook
├── build_real_streambench_notebook.py    # generate experiment notebook
├── build_streambench_notebook.py
├── execute_notebook_inprocess.py
├── methodology.md                        # systematic review methodology
├── benchmark_anatomy_analysis.md         # benchmark anatomy analysis
├── continual_learning_agent_benchmarks.md
├── results/                              # real run outputs (csv)
├── docs/
└── references.bib
```

## Notes

- Model checkpoints and raw experiment data are not included in this repo (see `.gitignore`).
