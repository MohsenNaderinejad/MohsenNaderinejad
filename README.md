<p align="center">
  <img src="assets/boot.svg" width="100%" alt="Boot log: Mohsen Naderinejad, CS at the University of Tehran. Hardware, automata, algorithms, services and learning modules load; embodied-os is still waiting.">
</p>

<p align="center">
  <a href="https://mohsennaderinejad.github.io"><b>Interactive site</b></a> ·
  <a href="mailto:mhsn.naderinejad@gmail.com">Email</a> ·
  <a href="https://mohsennaderinejad.github.io/ant-q-reinforcement-learning/">Ant-Q talk</a>
</p>

I build things from the bottom up to see how they work, and then try to make them faster, cheaper and harder to break. I'm happiest in the layer between hardware and software: compilers, runtimes, scheduling, secure execution. My second direction is reinforcement learning, where I'm interested in agents that have to pay for what they observe. The two directions meet in embodied AI: a robot is a computer that can't afford to crash.

## Questions I keep coming back to

> **What should a robot's operating system do when a sensor starts lying?**
> Detecting the fault is the easy part. The hard part is staying useful while you do it.

> **When is a measurement worth what it costs?**
> Sensing takes time, energy and sometimes a human's attention. An agent should know when to look and when to trust what it already knows.

> **How do you schedule when a missed deadline means something falls over?**
> On a server, a late result is just slow. On a legged robot, it means the robot is on the floor.

> **What does a secure execution environment look like when the attacker can touch the hardware?**
> I'm new to hardware security, and this is the question pulling me in.

## The stack

Every layer links to its section on the site. Read it top-down to see where I'm heading, or bottom-up to see how I got here.

<a href="https://mohsennaderinejad.github.io/#layer-embodied"><img src="assets/stack-embodied.svg" width="100%" alt="embodied systems: next"></a>
<a href="https://mohsennaderinejad.github.io/#layer-ml"><img src="assets/stack-ml.svg" width="100%" alt="learning and optimization: ant-q, ga-tsp, moaco"></a>
<a href="https://mohsennaderinejad.github.io/#layer-sy"><img src="assets/stack-sy.svg" width="100%" alt="systems and servers: nightcrawlers, karsoogh-26, ts-system, docqa-llm"></a>
<a href="https://mohsennaderinejad.github.io/#layer-al"><img src="assets/stack-al.svg" width="100%" alt="algorithms: tapnap"></a>
<a href="https://mohsennaderinejad.github.io/#layer-th"><img src="assets/stack-th.svg" width="100%" alt="theory of computation: automata-simulator"></a>
<a href="https://mohsennaderinejad.github.io/#layer-hw"><img src="assets/stack-hw.svg" width="100%" alt="hardware: mano-basic-computer"></a>

## Today's colony

<img src="assets/colony.svg" width="100%" alt="An ant colony solving today's random 40-city traveling salesman problem">

Every night a [GitHub Action](.github/workflows/colony.yml) generates a new random 40-city map, runs an ant colony on it and redraws this picture. [The script](scripts/colony.py) is about 150 lines of standard-library Python. The amber web is the pheromone the colony left behind, and the bright line is the best tour, shown at each point where it improved. You can tune the colony yourself on [the site](https://mohsennaderinejad.github.io/#colony).

## Featured

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/MohsenNaderinejad/Mano-Basic-Computer"><img src="https://raw.githubusercontent.com/MohsenNaderinejad/Mano-Basic-Computer/main/images/main.png" alt="Mano Basic Computer top-level circuit"></a>
<b><a href="https://github.com/MohsenNaderinejad/Mano-Basic-Computer">Mano Basic Computer</a></b><br>
A 16-bit computer built from gates up, in 37 subcircuits. It fetches, decodes, executes and services interrupts.
</td>
<td width="50%" valign="top">
<a href="https://mohsennaderinejad.github.io/ant-q-reinforcement-learning/"><img src="https://raw.githubusercontent.com/MohsenNaderinejad/ant-q-reinforcement-learning/main/img/overview.jpg" alt="All 30 slides of the Ant-Q talk"></a>
<b><a href="https://mohsennaderinejad.github.io/ant-q-reinforcement-learning/">Ant-Q: RL meets ant colonies</a></b><br>
A talk and companion article on putting a Q-learning rule inside an ant colony, with a live double-bridge simulation.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/MohsenNaderinejad/ga-tsp-operator-study"><img src="https://raw.githubusercontent.com/MohsenNaderinejad/ga-tsp-operator-study/main/figures/best_tour.png" alt="Best tour found by the genetic algorithm"></a>
<b><a href="https://github.com/MohsenNaderinejad/ga-tsp-operator-study">GA operator study</a></b><br>
Which GA operators actually matter on a 35-city TSP, checked against the exact optimum. The best run came within 0.36% of it.
</td>
<td width="50%" valign="top">
<a href="https://github.com/MohsenNaderinejad/moaco-test-selection"><img src="https://raw.githubusercontent.com/MohsenNaderinejad/moaco-test-selection/main/figures/fig_release_exact.png" alt="ACO archives against the exact Pareto front"></a>
<b><a href="https://github.com/MohsenNaderinejad/moaco-test-selection">Multi-objective ACO for test selection</a></b><br>
Picks regression tests by trading time against coverage. It reaches 99.77% of the exact Pareto front's hypervolume.
</td>
</tr>
</table>

**Also built:**
- [**NightCrawlers**](https://github.com/MohsenNaderinejad/NightCrawlers): a 2D action game with an authoritative multiplayer server, about 13,500 lines of Python. Team of three, and I did most of it.
- **Karsoogh 26**: the Django backend and game logic for a national math event, with 80 teams of three on the site at once.
- [**TapNap**](https://github.com/MohsenNaderinejad/TapNap): five constrained routing problems on a freight network, in C++.
- [**Automata-Simulator**](https://github.com/MohsenNaderinejad/Automata-Simulator): DFA and DPDA simulators that explain every accept and reject.
- [**TS-System**](https://github.com/MohsenNaderinejad/TS-System): a terminal exam platform in C++17, about 4,800 lines.
- [**DocQA-LLM**](https://github.com/MohsenNaderinejad/DocQA-LLM): a retrieval-augmented question-answering backend in Django.
- [**MSCS-GAME**](https://github.com/MohsenNaderinejad/MSCS-GAME): a Godot puzzle adventure built by a team of eight.

## Toolbox

| | |
|---|---|
| **Languages** | Python, C++17, C, Bash, GDScript |
| **Networking and systems** | TCP sockets, multithreading, lock-based concurrency, digital logic design in Logisim |
| **Reinforcement learning and optimization** | Q-learning, ant colony optimization, genetic algorithms, multi-objective optimization, integer programming (HiGHS), Kruskal-Wallis and Mann-Whitney tests |
| **Backend** | Django, Django REST Framework, REST API design, Django ORM with row-level locking, SQLAlchemy, pytest |
| **AI and LLM engineering** | retrieval-augmented generation, LangChain, sentence-transformers embeddings, LLM response evaluation and rubric design |
| **Data analysis** | NumPy, SciPy, Pandas, Matplotlib, Seaborn, Jupyter |
| **Infrastructure and tools** | Linux (Ubuntu), Git, GitHub, GitHub Actions CI/CD, nginx static serving, CMake, Make, LaTeX |
| **Concepts** | object-oriented design, graph algorithms, complexity analysis |
| **Certifications** | Quera: [Backend with Django](https://quera.org/certificate/AA6ubH1V/), [Linux System Administration](https://quera.org/certificate/ioUx9Bpm/), [Data Analysis with Python](https://quera.org/certificate/TjLPxlct/), [Git](https://quera.org/certificate/yPqP1jO9/) |

## Outside of code

I'm a teaching assistant at the University of Tehran and have held five appointments so far: Advanced Programming, Basic Programming (C++ and Python), Linear Algebra, and Calculus I and II. I write the oral exam rubrics used to tell whether a student understands a submitted solution or just copied it.
