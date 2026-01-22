# \# Local AI Agent with Semantic Kernel \& Llama 3.2

# 

# This project demonstrates how to build a private, local "Sales Manager" AI Agent using \*\*Microsoft Semantic Kernel\*\* and \*\*Ollama\*\*. The agent can query a local hardware inventory and provide structured price quotes without any data leaving your machine.

# 

# \## 🚀 Key Features

# \- \*\*Local LLM:\*\* Powered by Llama 3.2 via Ollama.

# \- \*\*Agentic Reasoning:\*\* Uses Semantic Kernel's `ChatCompletionAgent` to orchestrate tool calls.

# \- \*\*Custom Plugins:\*\* A Python-based hardware inventory system (the "Clerk") that the AI can query.

# \- \*\*Privacy First:\*\* No API keys or cloud billing required.

# 

# \## 🛠️ Prerequisites

# 1\. \*\*Python 3.10+\*\*: Ensure you have Python installed.

# 2\. \*\*Ollama\*\*: Download and install from \[ollama.com](https://ollama.com).

# 3\. \*\*Llama 3.2\*\*: Once Ollama is installed, pull the model:

# &nbsp;  ```bash

# &nbsp;  ollama pull llama3.2

