# 🚀 Agent-DeepDive: Hardcore AI Agent Implementation

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)

> **From Zero to Hero:** A comprehensive guide to building high-performance AI Agents from scratch. No black boxes, just pure logic and code.

## 🌟 Why this project?
Unlike typical tutorials that rely heavily on frameworks like LangChain, this repository focuses on the **underlying principles** of Agent architecture. It is designed for developers who want to understand the "ReAct" paradigm, tool orchestration, and state management at a granular level.

**Key Features:**
-   **Pure Python Implementation:** Hand-coded ReAct Agent loop (Observation -> Thought -> Action).
-   **Algorithm-Driven Tools:** Integrates complex mathematical logic (e.g., robust regression) as Agent tools, showcasing how to bridge LLMs with traditional algorithms.
-   **Extensible Architecture:** Easy to swap LLM backends (OpenAI, Ollama, DeepSeek) and add custom tools.

## 🏗️ Architecture
The agent follows the standard **ReAct (Reasoning + Acting)** loop:
1.  **User Input:** The task is received.
2.  **LLM Reasoning:** The model decides *what* to do and *which* tool to use.
3.  **Tool Execution:** Python functions execute the logic (e.g., data calculation).
4.  **Observation:** The result is fed back to the LLM.
5.  **Final Answer:** The loop repeats until the task is complete.

## 🛠️ Installation
```bash
git clone https://github.com/YOUR_USERNAME/Agent-DeepDive.git
cd Agent-DeepDive
pip install -r requirements.txt