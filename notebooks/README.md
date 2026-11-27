# NLPE@LRZ — Hands-on Jupyter notebooks

This folder turns the seven **Node-Level Performance Engineering @ LRZ** hands-on
exercises into **one Jupyter notebook each**, designed as a participant workbook for
the course's NHR@FAU *Fritz* JupyterHub.

The notebooks are **reference-free**: they contain the course instructions, the
verbatim command blocks, links to the example code, the questions to answer, and
**blank fill-in tables** where participants record their own measured numbers. No
reference solutions are embedded; solutions can be added later.

## Notebooks

| File | Hands-on | Source code (this repo) |
|------|----------|-------------------------|
| `01-Logging-in.ipynb` | Logging in | — (JupyterHub setup) |
| `02-Divide.ipynb` | The divide instruction | `../codes/DIV` |
| `03-Bandwidth.ipynb` | Topology, affinity & memory bandwidth | `../codes/BWBENCH` |
| `04-PerfCounters.ipynb` | Performance counters & memory bandwidth | `../codes/BWBENCH` |
| `05-DMVM.ipynb` | Dense matrix-vector multiplication | `../codes/DMVM` |
| `06-MiniMD.ipynb` | Analyzing the MiniMD proxy app | `../codes/MINIMD` |
| `07-MFCG.ipynb` | Matrix-free CG solver | `../codes/MFCG` |

Each notebook follows a consistent pattern:

- **`Run` blocks** — the verbatim course commands to type into a **JupyterHub
  terminal** (Intel `icx`/`ifx`/`ifort`, Slurm `srun`, LIKWID). These are the *actual*
  experiments.
- **`Source` links** — relative links back to the example code in `../codes/`.
- **Questions** — the exercise's numbered questions as markdown.
- **Fill-in tables** — blank tables/placeholders for the participant's own measured
  values (no reference answers included).

## How to use

1. In JupyterHub on Fritz, open one of the notebooks (it should sit in the same `NLPE`
   tree as `codes/`).
2. In a **terminal**, run the commands in each `Run` block (after `module load
   intel likwid intelmpi`).
3. Fill in the blank tables with your measured numbers and answer the questions.

> MiniMD (hand-on #6) needs Intel MPI and the cluster. Logging in (hand-on #1) is
> markdown-only.

## Regenerating the notebooks

The notebooks are produced by **`build_all.py`**. To regenerate all seven:

```bash
python3 build_all.py        # writes 01-Logging-in.ipynb … 07-MFCG.ipynb
```

Solutions (reference answers) are intentionally not embedded; add them later either by
editing the generated `.ipynb` files or by extending `build_all.py`.
