#!/usr/bin/env python3
"""Generate one Jupyter notebook per NLPE@LRZ Hands-On exercise.

These are REFERENCE-FREE participant workbooks: each notebook contains the
course instructions, the verbatim command "Run" blocks, links to the example
code in ../codes/, the questions to answer, and BLANK fill-in tables where
participants record their own measured numbers. No reference solutions are
embedded; solutions will be added later.

Output (in notebooks/):
    01-Logging-in.ipynb   Logging in (markdown only)
    02-Divide.ipynb       The divide instruction
    03-Bandwidth.ipynb    Topology, affinity & memory bandwidth
    04-PerfCounters.ipynb Performance counters & memory bandwidth
    05-DMVM.ipynb         Dense matrix-vector multiplication
    06-MiniMD.ipynb       Analyzing the MiniMD proxy app
    07-MFCG.ipynb         Matrix-free CG solver

Run:  python3 build_all.py
"""
import json
import sys
import uuid
from pathlib import Path

HERE = Path(__file__).resolve().parent


def md(title="", body=""):
    src = (title + "\n\n" + body) if title else body
    return {"cell_type": "markdown", "id": uuid.uuid4().hex,
            "metadata": {}, "source": src}


def build_notebook(cells, name, title):
    nb = {
        "cells": cells,
        "metadata": {
            "kernelspec": {"name": "python3", "display_name": "Python 3 (ipykernel)",
                           "language": "python"},
            "language": "python",
            "name": name,
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }
    out = HERE / (name + ".ipynb")
    with open(out, "w") as f:
        json.dump(nb, f, indent=2, ensure_ascii=False)
    return out


# ---------------------------------------------------------------------------
# Exercise 1: Logging in (markdown only)
# ---------------------------------------------------------------------------
def build_logging_in():
    cells = [
        md("Hands-on 1 — Logging in to the NHR@FAU Fritz cluster",
           "This first exercise gets you onto the course compute cluster. There is no "
           "code to compile here; the steps below are performed in the **Fritz "
           "JupyterHub web interface**. No terminal commands are required."),
        md("Step 1 — request a personalized link",
           "Go to the course access page:\n\n"
           "  <https://hub.nhr.fau.de/jupyter-training-nlpe-access.php>\n\n"
           "You will see a simple web form. **Enter the exact email address you used "
           "to register.** You will receive an email with a new link that finally "
           "opens your JupyterHub."),
        md("Step 2 — start your server",
           "Open the link from the email. A page opens with a big button **\"Start my "
           "Server\"**. Click it, then choose the first (default) server option. This "
           "launches a cluster job and starts your JupyterHub instance, which runs "
           "for a maximum of **four hours** on one node of Fritz."),
        md("Step 3 — open a terminal",
           "On the Jupyter *Launcher* page, open a **Terminal** (under the launcher's "
           "terminal tile). This opens a shell **on the compute node**, which is where "
           "all the module loads and benchmark commands in the later exercises run."),
        md("Step 4 — check your course files",
           "A number of directories are already present in your `$HOME/NLPE` folder. "
           "These contain the example codes you will work on during the course:\n\n"
           "```bash\n"
           "$ ls $HOME/NLPE\n"
           "```\n\n"
           "**If you mess up and want to start fresh**, there is a clean copy of all "
           "files in `~r00v0001/NLPE`."),
        md("Closing the terminal and the server",
           "If you close the terminal, go back to the **Launcher** page and open a new "
           "terminal to return to the compute node.\n\n"
           "After the course, **please shut the server down**:\n\n"
           "1. Menu **File → Hub Control Panel** (opens a new browser tab).\n"
           "2. Click the **\"Stop My Server\"** button."),
    ]
    return cells


# ---------------------------------------------------------------------------
# Exercise 2: The divide instruction (codes/DIV)
# ---------------------------------------------------------------------------
def build_divide():
    cells = [
        md("Hands-on 2 — The divide instruction (codes/DIV)",
           "We calculate \\(\\pi\\) by numerically integrating \\(\\pi=\\int_0^1 "
           "\\frac{4}{1+x^2}\\,\\mathrm dx\\) with the **mid-point rule**, summing "
           "rectangles of width \\(\\Delta x\\) and height \\(f(x_i)\\):\n\n"
           "```c\n"
           "int SLICES = 2000000000;\n"
           "double delta_x = 1.0/SLICES;\n"
           "for (int i=0; i < SLICES; i++) {\n"
           "  x = (i+0.5)*delta_x;\n"
           "  sum += (4.0 / (1.0 + x * x));\n"
           "}\n"
           "Pi = sum * delta_x;\n"
           "```\n\n"
           "The loop body contains a **floating-point divide**, which is what we are "
           "studying here."),
        md("Compile with the Intel compiler",
           "Example programs are in `codes/DIV` "
           "([`div.c`](../codes/DIV/div.c), [`div.f90`](../codes/DIV/div.f90)). "
           "Run in a **JupyterHub terminal**:\n\n"
           "```bash\n"
           "$ cd $HOME/NLPE/codes/DIV\n"
           "$ module load intel\n"
           "$ icx -std=c99 -O3 -xHOST -qopt-zmm-usage=high div.c -o div.exe\n"
           "```\n\n"
           "or, for Fortran:\n\n"
           "```bash\n"
           "$ ifx -O3 -xHOST -qopt-zmm-usage=high div.f90 -o div.exe\n"
           "```\n\n"
           "This compiles with the largest SIMD width on this CPU (512 bit)."),
        md("Run with a fixed clock",
           "Check that the code computes an approximation to \\(\\pi\\), and look at "
           "the runtime and performance in MFlop/s on one core. **Fix the clock "
           "frequency** by wrapping the run with `srun`:\n\n"
           "```bash\n"
           "$ srun --cpu-freq=2400000-2400000:performance ./div.exe\n"
           "```\n\n"
           "This sets the clock to its base value of **2.4 GHz**."),
        md("Questions 1–2",
           "1. How many **flops per second and per cycle** are performed?\n"
           "2. Assuming the divide dominates the runtime (everything else is hidden "
           "behind the divides), can you estimate the **throughput of a divide** in "
           "CPU cycles?"),
        md("Fill in — your measured values",
           "Record the runtime and the derived flop rate for the default build "
           "(`-O3 -xHOST -qopt-zmm-usage=high`):\n\n"
           "| quantity | value |\n"
           "|----------|-------|\n"
           "| runtime (s) | |\n"
           "| MFlop/s | |\n"
           "| flops/cycle | |\n"
           "| estimated divide throughput (cy/div) | |"),
        md("Questions 3–4 — other SIMD variants",
           "3. Compile successively with these options **instead of** "
           "`-O3 -xHOST -qopt-zmm-usage=high`:\n\n"
           "```bash\n"
           "$ icx -O3 -xAVX div.c -o div.exe\n"
           "$ icx -O3 -xSSE4.2 div.c -o div.exe\n"
           "$ icx -O1 -no-vec div.c -o div.exe\n"
           "```\n\n"
           "These produce AVX, SSE, and scalar code respectively. How does the divide "
           "**throughput** change? Did you expect this result?\n\n"
           "4. **(Advanced, day 2 or 3)** look at the assembly:\n\n"
           "```bash\n"
           "$ objdump -d div.exe | less\n"
           "# or have the compiler emit it:\n"
           "$ icc -std=c99 -O3 -xHOST -qopt-zmm-usage=high -S div.c\n"
           "```\n\n"
           "The divide instruction follows the pattern `[v]div[s|p]d`. What did the "
           "compiler do to make it all work as expected? Why can we see the raw "
           "divide throughput at all?"),
        md("Fill in — divide throughput per variant",
           "| compile options | SIMD width | runtime (s) | MFlop/s | cycles/divide |\n"
           "|-----------------|------------|-------------|---------|---------------|\n"
           "| `-O3 -xHOST -qopt-zmm-usage=high` | AVX-512 | | | |\n"
           "| `-O3 -xAVX` | AVX | | | |\n"
           "| `-O3 -xSSE4.2` | SSE | | | |\n"
           "| `-O1 -no-vec` | scalar | | | |"),
    ]
    return cells


# ---------------------------------------------------------------------------
# Exercise 3: Topology, affinity & memory bandwidth (codes/BWBENCH)
# ---------------------------------------------------------------------------
def build_bandwidth():
    cells = [
        md("Hands-on 3 — Topology, affinity & memory bandwidth (codes/BWBENCH)",
           "Compile a threaded OpenMP bandwidth benchmark, explore node topology with "
           "`likwid-topology`, control thread affinity with `likwid-pin`, and find the "
           "**maximum sustained memory bandwidth** for one socket and a full node. The "
           "benchmark code is in `codes/BWBENCH` "
           "([`bwBench.c`](../codes/BWBENCH/bwBench.c), "
           "[`bwBench.f90`](../codes/BWBENCH/bwBench.f90))."),
        md("1 — Explore node topology",
           "Run in a **JupyterHub terminal**:\n\n"
           "```bash\n"
           "$ likwid-topology -g | less -S\n"
           "```\n\n"
           "(`less -S` enables horizontal panning - the output is too wide for most "
           "screens.)"),
        md("Fill in — topology",
           "| question | your answer |\n"
           "|----------|-------------|\n"
           "| cores per socket | |\n"
           "| cores per node | |\n"
           "| SMT enabled? | |\n"
           "| LLC size per socket (MB) | |\n"
           "| number of ccNUMA domains | |\n"
           "| total installed memory | |"),
        md("2 — Compile the benchmark",
           "```bash\n"
           "$ module load intel\n"
           "$ icx -Ofast -xHost -std=c99 -qopenmp -o bwBench-ICC bwBench.c\n"
           "```\n\n"
           "or Fortran:\n\n"
           "```bash\n"
           "$ ifx -Ofast -xHost -qopenmp -o bwBench-ICC bwBench.f90\n"
           "```\n\n"
           "BWBENCH runs several data-streaming loops on large arrays and reports the "
           "observed memory bandwidth per loop - an improved STREAM."),
        md("3 — Run: 18 threads, no pinning",
           "```bash\n"
           "$ srun --cpu-freq=2400000-2400000:performance env OMP_NUM_THREADS=18 ./bwBench-ICC\n"
           "```\n\n"
           "Repeat several times.\n\n"
           "1. Do the results fluctuate?\n"
           "2. By how much?"),
        md("4 — Run: 18 threads pinned to socket 0",
           "```bash\n"
           "$ module load likwid\n"
           "$ srun --cpu-freq=2400000-2400000:performance likwid-pin -c S0:0-17 ./bwBench-ICC\n"
           "```\n\n"
           "1. Is the performance different? If yes, why?\n"
           "2. Can you recover the previous (best) performance result?"),
        md("Fill in — pinning observations",
           "| setup | bandwidth range (GB/s) | fluctuation |\n"
           "|-------|-------------------------|-------------|\n"
           "| 18 threads, unpinned | | |\n"
           "| 18 threads, pinned S0:0-17 | | |"),
        md("5 — Scaling within one ccNUMA domain (1 → 18 cores)",
           "```bash\n"
           "$ for nt in $(seq 1 18); do \\\n"
           "    likwid-pin -q -c E:M0:${nt}:1:1 ./bwBench-ICC; done\n"
           "```\n\n"
           "Answer:\n"
           "1. What is the **maximum memory bandwidth** in GB/s?\n"
           "2. Which benchmark case reaches the highest bandwidth?\n"
           "3. At which core count can you **saturate** main memory?\n"
           "4. Does the clock frequency affect bandwidth at 1 core and/or 18 cores?"),
        md("Fill in — scaling",
           "| threads | best bandwidth (GB/s) | kernel |\n"
           "|---------|------------------------|--------|\n"
           "| 1 | | |\n"
           "| 2 | | |\n"
           "| 4 | | |\n"
           "| 8 | | |\n"
           "| 16 | | |\n"
           "| 18 | | |\n\n"
           "Maximum memory bandwidth: ____ GB/s at ____ threads.\n\n"
           "Does the clock frequency matter (1 core / 18 cores)?"),
    ]
    return cells


# ---------------------------------------------------------------------------
# Exercise 4: Performance counters & memory bandwidth (codes/BWBENCH)
# ---------------------------------------------------------------------------
def build_perfcounters():
    cells = [
        md("Hands-on 4 — Performance counters & memory bandwidth (codes/BWBENCH)",
           "Analyze and **predict** the data-access pattern of typical streaming loops, "
           "then validate your read/write prediction with `likwid-perfctr`. Use the "
           "marker-instrumented benchmark in `codes/BWBENCH` "
           "([`bwBench-likwid.c`](../codes/BWBENCH/bwBench-likwid.c), "
           "[`bwBench-likwid.f90`](../codes/BWBENCH/bwBench-likwid.f90))."),
        md("Prepare — analyze the benchmark code",
           "Study the bwBench source and **derive the read:write data-volume relation** "
           "for all benchmark cases. Take into account possible **write-allocate "
           "transfers**!"),
        md("Fill in — predicted read:write ratio",
           "| kernel | expected read:write | notes (write-allocate?) |\n"
           "|--------|---------------------|-------------------------|\n"
           "| init | | |\n"
           "| copy | | |\n"
           "| update | | |\n"
           "| triad | | |\n"
           "| daxpy | | |\n"
           "| striad | | |\n"
           "| sdaxpy | | |"),
        md("Compile the instrumented binary",
           "In a **JupyterHub terminal**:\n\n"
           "```bash\n"
           "$ module load likwid intel\n"
           "$ icx -Ofast -xHost -fno-alias -std=c99 -qopenmp -DLIKWID_PERFMON \\\n"
           "      ${LIKWID_INC} -o bwBench-perf bwBench-likwid.c ${LIKWID_LIB} -llikwid\n"
           "```\n\n"
           "or Fortran:\n\n"
           "```bash\n"
           "$ ifx -Ofast -xHost -fno-alias -qopenmp ${LIKWID_INC} \\\n"
           "      -o bwBench-perf bwBench-likwid.f90 ${LIKWID_LIB} -llikwid\n"
           "```\n\n"
           "These use module variables from the likwid module, so they are not portable "
           "to other systems."),
        md("Run 1 — single core, MEM group",
           "```bash\n"
           "$ likwid-perfctr -g MEM -C S0:0 -m ./bwBench-perf\n"
           "```\n\n"
           "Concentrate on the **COPY, TRIAD, and DAXPY** loops. Look at:\n"
           "- memory **read** data volume\n"
           "- memory **write** data volume\n"
           "- overall memory bandwidth\n\n"
           "Questions:\n"
           "1. Is there anything unexpected in the data?\n"
           "2. Does the benchmark's reported bandwidth match likwid's?"),
        md("Run 2 — all cores on one ccNUMA domain",
           "```bash\n"
           "$ likwid-perfctr -g MEM -C S0:0-17 -m ./bwBench-perf\n"
           "```\n\n"
           "Questions:\n"
           "1. Is anything different from the single-core run (look at the data "
           "volumes)?\n"
           "2. What could have happened?"),
        md("Fill in — measured read/write volumes (single core)",
           "| kernel | read GB | write GB | HW bandwidth GB/s | measured r:w |\n"
           "|--------|---------|----------|-------------------|--------------|\n"
           "| init | | | | |\n"
           "| copy | | | | |\n"
           "| update | | | | |\n"
           "| triad | | | | |\n"
           "| daxpy | | | | |\n"
           "| striad | | | | |\n"
           "| sdaxpy | | | | |"),
    ]
    return cells


# ---------------------------------------------------------------------------
# Exercise 5: Dense matrix-vector multiplication (codes/DMVM)
# ---------------------------------------------------------------------------
def build_dmvm():
    cells = [
        md("Hands-on 5 — Dense matrix-vector multiplication (codes/DMVM)",
           "Explore the performance properties of dense matrix-vector multiplication:\n\n"
           "```c\n"
           "for (int c=0; c<N_cols; c++)\n"
           "  for (int r=0; r<N_rows; r++)\n"
           "    y[r] = y[r] + a[c*N_rows+r] * x[c];\n"
           "```\n\n"
           "Code is in `codes/DMVM` ([`C/dmvm.c`](../codes/DMVM/C/dmvm.c), "
           "[`F90/dmvm.f90`](../codes/DMVM/F90/dmvm.f90))."),
        md("Part 1 — build and benchmark the scan",
           "In a **JupyterHub terminal**:\n\n"
           "```bash\n"
           "$ cd $HOME/NLPE/codes/DMVM\n"
           "$ icx -Ofast -xHost -std=c99 -o ./dmvm ./dmvm.c\n"
           "# test (takes rows and columns as args):\n"
           "$ srun --cpu-freq=2400000-2400000:performance likwid-pin -c S0:2 ./dmvm 5000 5000\n"
           "# scan rows, keep columns constant at 10000:\n"
           "$ srun --cpu-freq=2400000-2400000:performance ./bench.pl C/dmvm 10000 | tee bench.dat\n"
           "$ gnuplot bench.plot\n"
           "```\n\n"
           "`bench.pl` keeps `N_cols` fixed and scans `N_rows` from 1000 to 200000, "
           "stopping when the working set exceeds 2 GB. **It is important to fix the "
           "clock frequency!**\n\n"
           "What do we expect from static code analysis? What does this mean for "
           "benchmark planning? What do we learn from the result?"),
        md("Fill in — static analysis expectation (Part 1)",
           "| quantity | your prediction |\n"
           "|----------|-----------------|\n"
           "| bytes read/iter (a[], x[], y[]) | |\n"
           "| bytes written/iter | |\n"
           "| expected performance (MFlop/s) | |\n\n"
           "Observations from the scan plot (attach/note the shape):"),
        md("Part 2 — performance profiling with the LIKWID marker API",
           "Instrument the source with the marker API and scan the traffic:\n\n"
           "```bash\n"
           "$ icx -Ofast -xHost -std=c99 -DLIKWID_PERFMON -o ./dmvm \\\n"
           "      $LIKWID_INC ./dmvm-marker.c $LIKWID_LIB -llikwid\n"
           "# test:\n"
           "$ likwid-perfctr -C S0:3 -g MEM_DP -m ./dmvm 15000 10000\n"
           "# scan (last arg is the LIKWID group):\n"
           "$ ./bench-perf.pl C/dmvm 10000 MEM\n"
           "```\n\n"
           "Output columns: number of rows, performance, bytes transferred to/from "
           "memory per iteration. Use `L2` or `L3` for cache traffic. **Frequency "
           "fixing is not needed here** (we measure traffic, not performance).\n\n"
           "What are your observations? Can you correlate performance drops with "
           "traffic behavior? Which data structure is responsible? (Optional: change "
           "`1:2` to `1:3` in `bench.plot` to plot traffic vs rows.)"),
        md("Fill in — measured traffic (Part 2)",
           "Record rows / traffic for a few representative N_rows (e.g. around any "
           "performance drop you see):\n\n"
           "| N_rows | MFlop/s | MEM MB/iter | L2 MB/iter | L3 MB/iter |\n"
           "|--------|---------|-------------|------------|------------|\n"
           "| | | | | |\n"
           "| | | | | |\n"
           "| | | | | |\n"
           "| | | | | |\n\n"
           "Which data structure is responsible for the traffic change?"),
        md("Part 3 (optional) — spatial cache blocking & OpenMP",
           "Plan and implement **spatial cache blocking**, configurable for a target "
           "cache. Re-benchmark (without `-DLIKWID_PERFMON`) and validate with "
           "profiling. Then parallelize both the initial and optimized versions with "
           "OpenMP - take care of the **reduction on `y[]`** - and scale within one "
           "socket. See the optimized sources "
           "([`dmvm-marker-opt.c`](../codes/DMVM/C/dmvm-marker-opt.c), "
           "[`dmvm-omp.c`](../codes/DMVM/C/dmvm-omp.c))."),
    ]
    return cells


# ---------------------------------------------------------------------------
# Exercise 6: Analyzing the MiniMD proxy app (codes/MINIMD)
# ---------------------------------------------------------------------------
def build_minimd():
    cells = [
        md("Hands-on 6 — Analyzing the MiniMD proxy app (codes/MINIMD)",
           "Quantify and compare the effectiveness of **SIMD vectorization** for a "
           "molecular-dynamics force calculation, and verify with hardware counters. "
           "The code is in `codes/MINIMD` "
           "([`src/force_lj.cpp`](../codes/MINIMD/src/force_lj.cpp)). "
           "This exercise needs Intel MPI and the cluster."),
        md("The two algorithms",
           "1. **Full-neighbor**: for each particle, consider all relevant neighbors "
           "and add up the forces they exert on it. By Newton's 3rd law forces work "
           "both ways, so all forces are computed twice.\n"
           "2. **Half-neighbor**: for each neighbor, accumulate the force on the "
           "current particle **and** the opposing force on the neighbor - almost half "
           "the work.\n\n"
           "Which is better suited for SIMD vectorization? (See "
           "`ForceLJ::compute_halfneigh` lines 79-139 and "
           "`ForceLJ::compute_fullneigh` lines 148-204 in "
           "[`force_lj.cpp`](../codes/MINIMD/src/force_lj.cpp).)"),
        md("Compile four variants",
           "```bash\n"
           "$ cd $HOME/NLPE/codes/MINIMD\n"
           "$ module load intel intelmpi likwid\n"
           "$ make          # -> miniMD-ICC\n"
           "```\n\n"
           "Edit `include_ICC.mk` to select the OPTS, then `make clean && make` and "
           "rename each binary: `miniMD-novec`, `miniMD-SSE`, `miniMD-AVX2`, "
           "`miniMD-AVX512`. **For proper SIMD add `-DUSE_SIMD`** (already set up in "
           "the include file); for the non-vectorized version do not use it."),
        md("Run benchmark with hardware counters",
           "```bash\n"
           "$ cd data\n"
           "$ likwid-mpirun --mpi intelmpi -np 1 ../miniMD-<VERSION> -h      # options\n"
           "$ likwid-mpirun --mpiopts \"--cpu-freq=2400000-2400000:performance\" \\\n"
           "      --mpi slurm -np 1 -g FLOPS_DP -m ../miniMD-<VERSION> --half_neigh <0|1>\n"
           "```\n\n"
           "Run all 8 combinations (4 variants x {half_neigh 1, 0}). Record the "
           "FLOPS_DP events `INSTR_RETIRED_ANY`, the four "
           "`FP_ARITH_INST_RETIRED_*` scalar/packed events, plus the derived "
           "`wallclock`, `CPI`, and `vectorization ratio`."),
        md("Fill in — FLOPS_DP results (half-neigh = 1)",
           "| variant | INSTR_RETIRED | FP scalar | 128B | 256B | 512B | wallclock (s) | CPI | vec. ratio |\n"
           "|---------|---------------|-----------|------|------|------|---------------|-----|------------|\n"
           "| novec | | | | | | | | |\n"
           "| SSE | | | | | | | | |\n"
           "| AVX2 | | | | | | | | |\n"
           "| AVX512 | | | | | | | | |"),
        md("Fill in — FLOPS_DP results (full-neigh = 0)",
           "| variant | INSTR_RETIRED | FP scalar | 128B | 256B | 512B | wallclock (s) | CPI | vec. ratio |\n"
           "|---------|---------------|-----------|------|------|------|---------------|-----|------------|\n"
           "| novec | | | | | | | | |\n"
           "| SSE | | | | | | | | |\n"
           "| AVX2 | | | | | | | | |\n"
           "| AVX512 | | | | | | | | |"),
        md("Analyze the results",
           "For each algorithm look at:\n"
           "- percentage of FP-arithmetic instructions (useful work) vs total "
           "instructions (processor work)\n"
           "- vectorization ratio (see the FLOPS_DP group help)\n"
           "- CPI as the central execution-efficiency metric\n\n"
           "Set up the relations: total instructions of `<SSE|AVX2|AVX512>` vs "
           "`novec` (for HN/FN each); arithmetic instructions of vectorized vs novec; "
           "total instructions of every FN version vs the same HN version.\n\n"
           "Questions: is autovectorization effective for HN/FN? Can you interpret the "
           "runtimes - what role does CPI play? How do the versions compare in actual "
           "user work, and how does this change with vectorized code?"),
        md("Fill in — summary of relations & conclusions",
           "1. Is autovectorization effective for HN / FN?\n\n\n"
           "2. Can you interpret the runtimes? What role does CPI play?\n\n\n"
           "3. How do the versions compare in actual user work, and how does this "
           "change with vectorized code?\n\n"),
    ]
    return cells


# ---------------------------------------------------------------------------
# Exercise 7: Matrix-free CG solver (codes/MFCG)
# ---------------------------------------------------------------------------
def build_mfcg():
    cells = [
        md("Hands-on 7 — Matrix-free CG solver (codes/MFCG)",
           "Analyze a conjugate-gradient (CG) linear solver derived from HPCG. It is "
           "**matrix-free**: the coefficient matrix is hard-coded, so the sparse MVM "
           "is actually a Jacobi-like stencil update. Code is in `codes/MFCG` "
           "([`C/mfcg.c`](../codes/MFCG/C/mfcg.c), "
           "[`F90/mfcg.f90`](../codes/MFCG/F90/mfcg.f90))."),
        md("Build and run",
           "In a **JupyterHub terminal**:\n\n"
           "```bash\n"
           "$ cd $HOME/NLPE/codes/MFCG\n"
           "$ icx -Ofast -xHost -std=c99 -o ./mfcg ./mfcg.c\n"
           "# test (outer x inner grid dimensions):\n"
           "$ likwid-pin -c S0:2 ./mfcg 8000 20000\n"
           "```\n\n"
           "Fortran uses the old Intel compiler (ifx lacks gprof):\n\n"
           "```bash\n"
           "$ icx -c timingC.c\n"
           "$ ifort -Ofast -xHost -o ./mfcg timingC.o ./mfcg.f90\n"
           "```\n\n"
           "Performance is printed in millions of lattice-site updates per second "
           "(the whole algorithm, not just the stencil)."),
        md("Part 1 — time profile (gprof)",
           "Compile with `-pg`, run, then profile:\n\n"
           "```bash\n"
           "$ icx -Ofast -xHost -std=c99 -pg -o ./mfcg ./mfcg.c\n"
           "$ ./mfcg 8000 20000\n"
           "$ gprof ./mfcg\n"
           "```\n\n"
           "The result is a **flat profile** and a call graph. Look at the flat "
           "profile, think about what went wrong, fix it, and profile again.\n\n"
           "**What is the hot spot of the program?**"),
        md("Fill in — gprof hot spot (Part 1)",
           "Hot spot function: ____\n\n"
           "What is wrong / how did you fix it?\n\n"
           "Profile before vs after:"),
        md("Part 2 — OpenMP parallelization & Roofline",
           "The code already has OpenMP directives. Activate them and run on the "
           "physical cores of one ccNUMA domain:\n\n"
           "```bash\n"
           "$ icx -qopenmp -Ofast -xHost -std=c99 -o ./mfcg ./mfcg.c\n"
           "$ likwid-perfctr -C S0:0-17 -g MEM ./mfcg 8000 20000\n"
           "```\n\n"
           "Compare full-domain vs serial. Do you have a hypothesis about the "
           "bottleneck? Is it confirmed by the ~78 GB/s you measured in exercise 3? "
           "Build a **Roofline model** of the hot-spot loop and of the loop nest in "
           "`applyStencil()`."),
        md("Fill in — parallelization & roofline (Part 2)",
           "| setup | lattice updates/s |\n"
           "|-------|--------------------|\n"
           "| serial | |\n"
           "| 18 cores (one ccNUMA domain) | |\n\n"
           "Hypothesized bottleneck: ____\n\n"
           "Sketch/describe your Roofline model of the hot-spot loop and of "
           "`applyStencil()`:"),
        md("Part 3 — performance profiling (LIKWID markers)",
           "Instrument the hot-spot loop and `applyStencil()` with the marker API "
           "(source files provided). For threaded code, `LIKWID_MARKER_START()` must "
           "be called from **every** executing thread:\n\n"
           "```bash\n"
           "$ icx -qopenmp -Ofast -xHost -std=c99 -DLIKWID_PERFMON -o ./mfcg \\\n"
           "      $LIKWID_INC ./mfcg-marker.c $LIKWID_LIB -llikwid\n"
           "$ likwid-perfctr -C S0:0-17 -g MEM_DP -m ./mfcg 8000 20000\n"
           "```\n\n"
           "Does the hot-spot / applyStencil loop run per your Roofline prediction? "
           "Validate your model by checking the data-traffic volume (one vector's size "
           "is the product of the two arguments; the number of executions is in the "
           "likwid output). Continue with the other loops and test scaling from one "
           "socket to two if time allows."),
        md("Fill in — marker profiling (Part 3)",
           "| region | bytes transferred | measured BW (GB/s) | matches roofline? |\n"
           "|--------|-------------------|---------------------|------------------|\n"
           "| hot spot | | | |\n"
           "| applyStencil | | | |"),
        md("Part 4 — analysis, optimization, validation",
           "Can you think of an optimization that would improve the whole algorithm? "
           "Think about the overall bottleneck and how to reduce the **pressure** on "
           "it. Implement *something* you know will help, and validate the effect with "
           "measurements."),
        md("Fill in — optimization & validation (Part 4)",
           "Optimization implemented: ____\n\n"
           "Measured effect (before vs after):\n\n"),
    ]
    return cells


# ---------------------------------------------------------------------------
# Assemble & write all notebooks
# ---------------------------------------------------------------------------
BUILDERS = [
    ("01-Logging-in", "Logging in", build_logging_in),
    ("02-Divide", "The divide instruction", build_divide),
    ("03-Bandwidth", "Topology, affinity & memory bandwidth", build_bandwidth),
    ("04-PerfCounters", "Performance counters & memory bandwidth", build_perfcounters),
    ("05-DMVM", "Dense matrix-vector multiplication", build_dmvm),
    ("06-MiniMD", "Analyzing the MiniMD proxy app", build_minimd),
    ("07-MFCG", "Matrix-free CG solver", build_mfcg),
]


def main():
    written = []
    for name, title, builder in BUILDERS:
        cells = builder()
        out = build_notebook(cells, name, title)
        written.append(out)
        print("WROTE %-16s (%d cells)" % (out.name, len(cells)))
    try:
        from nbformat import read, validate
        for out in written:
            nb = read(str(out), as_version=4)
            validate(nb)
        print("nbformat VALIDATION OK for all %d notebooks" % len(written))
    except ImportError:
        print("nbformat not installed; JSON written for manual check")
    except Exception as e:
        print("nbformat VALIDATION FAILED:", repr(e))
    return written


if __name__ == "__main__":
    main()
