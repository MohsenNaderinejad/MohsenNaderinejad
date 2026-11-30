<p align="center">
  <img src="assets/header.svg" width="100%" alt="Mohsen Naderinejad: systems, security, reinforcement learning">
</p>

<p align="center">
  <a href="https://mohsennaderinejad.github.io"><b>Interactive site</b></a> ·
  <a href="mailto:mhsn.naderinejad@gmail.com">Email</a> ·
  <a href="https://mohsennaderinejad.github.io/ant-q-reinforcement-learning/">Ant-Q talk</a>
</p>

I'm a third-year CS student at the University of Tehran. I care about the layer where software meets hardware: compilers, runtimes, scheduling, secure execution. I want to make systems faster and cheaper to run, and then attack them to see where they break. My second direction is reinforcement learning, especially agents that have to pay for what they observe, where the real question is whether a measurement (or a question to a human) is worth its cost.

I like building things from the bottom up to see how they work. The projects below are where that has led so far.

## How the work fits together

```mermaid
flowchart BT
    HW["<b>Hardware</b><br/>Mano Basic Computer"]
    TH["<b>Theory of computation</b><br/>Automata-Simulator"]
    AL["<b>Algorithms</b><br/>TapNap"]
    SY["<b>Systems and servers</b><br/>NightCrawlers · TS-System · Karsoogh 26 · DocQA-LLM"]
    RL["<b>Learning and optimization</b><br/>Ant-Q · GA for TSP · Multi-objective ACO"]
    HW --> TH --> AL --> SY --> RL
```

Read it bottom to top: a CPU built from gates, the machines that define what it can compute, the algorithms that run on top, the servers built from those algorithms, and the learning methods that decide what to do with all of it.

## Projects

### Hardware and theory

**[Mano-Basic-Computer](https://github.com/MohsenNaderinejad/Mano-Basic-Computer)** · Logisim
A 16-bit computer built from gates up, in 37 subcircuits. It fetches, decodes, executes and services interrupts.
<details><summary>More</summary>

The ALU is assembled from single-bit slices, the control unit is split into one control logic unit per register, and the bus is driven by an encoder that turns every timing and decode signal into a three-bit select line. Only memory and flip-flops are Logisim built-ins.
</details>

**[Automata-Simulator](https://github.com/MohsenNaderinejad/Automata-Simulator)** · C++
DFA and DPDA simulators that validate a machine, run it step by step and explain why a string is accepted or rejected.
<details><summary>More</summary>

The DFA side finds unreachable and dead states and checks whether the language is empty. The DPDA side enforces determinism, supports epsilon transitions and accepts by final state or by empty stack, printing the stack after every move.
</details>

**[TapNap](https://github.com/MohsenNaderinejad/TapNap)** · C++
Five routing and analytics problems on a freight network, each solved with attention to the complexity bound.
<details><summary>More</summary>

Bottleneck queries on a changing fleet, shortest paths with one refuel, routing through timed traffic signals, both constraints at once, and order statistics with a balanced tree written from scratch.
</details>

### Systems and servers

**[NightCrawlers](https://github.com/MohsenNaderinejad/NightCrawlers)** · Python
A 2D action game with an online multiplayer mode backed by an authoritative game server. About 13,500 lines. Team of three; I did most of it.
<details><summary>More</summary>

The game engine, the multiplayer server, the matchmaker and the level editor are all written from scratch. The only runtime dependencies are Pygame and orjson.
</details>

**Karsoogh 26** · Django
The backend and game logic for a live event of Karsoogh, a national math enrichment program for NODET schools: 80 teams of three, all on the site at once.
<details><summary>More</summary>

I wrote the reservation cap, the expiry timers, floor reordering and the duel rules. The rest of the stack was other people's work.
</details>

**[TS-System](https://github.com/MohsenNaderinejad/TS-System)** · C++17
A terminal exam platform. Teachers build, publish and grade exams; students sit them under a time limit and get a report card with rank and class average. About 4,800 lines.

**[DocQA-LLM](https://github.com/MohsenNaderinejad/DocQA-LLM)** · Django, DRF
A document question-answering backend: upload `.docx` files, chunk and embed them, and answer questions using only what's in the documents. Built to a specification from Roshan.

### Learning and optimization

**[ant-q-reinforcement-learning](https://github.com/MohsenNaderinejad/ant-q-reinforcement-learning)** · [open the talk](https://mohsennaderinejad.github.io/ant-q-reinforcement-learning/)
A 30-slide talk and a companion article on Ant-Q, the 1995 algorithm that puts a Q-learning rule inside an ant colony.
<details><summary>More</summary>

The extended version (39 slides) adds returns, off-policy learning, a convergence sketch, a live double-bridge simulation and a four-city hand trace.
</details>

**[ga-tsp-operator-study](https://github.com/MohsenNaderinejad/ga-tsp-operator-study)** · Python
How much each operator in a genetic algorithm actually matters on a 35-city TSP, checked against the exact optimum. The best run came within 0.36% of it.
<details><summary>More</summary>

Across 24 operator combinations the choice matters a lot (Kruskal-Wallis p ≈ 4 × 10⁻¹²), but the top three tie within seed noise. Roulette selection only works when steady-state replacement supplies the pressure it lacks, and a bigger population beats more generations at equal run time.
</details>

**[moaco-test-selection](https://github.com/MohsenNaderinejad/moaco-test-selection)** · Python
An archive-based multi-objective ant colony that picks regression tests by trading test time against uncovered requirements. It reaches 99.77% of the exact Pareto front's hypervolume.
<details><summary>More</summary>

It beat both baselines in every seed. The study also shows why a weighted sum isn't enough: on the 12-test instance, 6 of the 10 exact Pareto points can't be reached by any choice of weights.
</details>

### For fun

**[MSCS-GAME (SphinxUT)](https://github.com/MohsenNaderinejad/MSCS-GAME)** · Godot
A puzzle adventure set in a stylized math and CS department, built by a team of eight.

## Tools I actually use

`Python` `C++` `C` `Django` `Git` `Linux` `Logisim`

## Outside of code

I'm a teaching assistant at the University of Tehran and have held five TA appointments so far, in courses including Advanced Programming and multivariable calculus.
