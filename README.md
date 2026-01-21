# 🎯 Choice Finder Agent

An intelligent decision-making assistant powered by **Google ADK** (Agent Development Kit) that helps users analyze options, weigh pros and cons, and make informed choices.

![Google ADK](https://img.shields.io/badge/Google%20ADK-1.0+-blue?style=for-the-badge&logo=google)
![Python](https://img.shields.io/badge/Python-3.10+-green?style=for-the-badge&logo=python)
![Gemini](https://img.shields.io/badge/Gemini-2.5%20Flash-purple?style=for-the-badge)

---

## 🌟 Features

| Feature | Description |
|---------|-------------|
| 🔍 **Multi-Option Analysis** | Compare multiple choices against custom criteria |
| ⚖️ **Pros & Cons Framework** | Deep-dive analysis of individual options |
| 📊 **Decision Matrix** | Weighted scoring system for objective comparison |
| 🎯 **Smart Recommendations** | Priority-based recommendation frameworks |

---

## 🏗️ Architecture

```mermaid
flowchart TB
    subgraph User["👤 User"]
        Q[/"Ask Decision Question"/]
    end

    subgraph Agent["🤖 Choice Finder Agent"]
        direction TB
        LLM["🧠 Gemini 2.5 Flash"]
        
        subgraph Tools["🛠️ Decision Tools"]
            T1["analyze_choices"]
            T2["pros_cons_analysis"]
            T3["decision_matrix"]
            T4["get_recommendation"]
        end
    end

    subgraph Output["📋 Output"]
        R1["Structured Analysis"]
        R2["Clear Recommendation"]
        R3["Next Steps"]
    end

    Q --> LLM
    LLM <--> T1
    LLM <--> T2
    LLM <--> T3
    LLM <--> T4
    LLM --> R1
    R1 --> R2
    R2 --> R3

    style Agent fill:#e8f4f8,stroke:#0077b6
    style Tools fill:#fff3cd,stroke:#ffc107
    style Output fill:#d4edda,stroke:#28a745
```

---

## 🔧 Tool Workflow

```mermaid
flowchart LR
    subgraph Input["📥 Input"]
        A["User's Decision"]
    end

    subgraph Analysis["🔬 Analysis Phase"]
        B["analyze_choices"]
        C["pros_cons_analysis"]
        D["decision_matrix"]
    end

    subgraph Decision["🎯 Decision Phase"]
        E["get_recommendation"]
    end

    subgraph Result["✅ Result"]
        F["Final Recommendation"]
    end

    A --> B
    A --> C
    A --> D
    B --> E
    C --> E
    D --> E
    E --> F

    style Input fill:#e3f2fd,stroke:#1976d2
    style Analysis fill:#fff8e1,stroke:#ff8f00
    style Decision fill:#f3e5f5,stroke:#7b1fa2
    style Result fill:#e8f5e9,stroke:#388e3c
```

---

## 🚀 Quick Start

### Prerequisites

- Python 3.10+
- Google API Key from [Google AI Studio](https://aistudio.google.com/apikey)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd choice-index
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv .venv
   
   # Windows PowerShell
   .venv\Scripts\Activate.ps1
   
   # macOS/Linux
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   # Copy the example env file
   copy choiceindex\.env.example choiceindex\.env
   
   # Edit .env and add your API key
   # GOOGLE_API_KEY=your_api_key_here
   ```

---

## ▶️ Running the Agent

### 🌐 Web UI (Recommended)

```bash
adk web
```

Open http://localhost:8000 and select **choiceindex** from the dropdown.

### 💻 Terminal

```bash
adk run choiceindex
```

---

## 🛠️ Available Tools

### 1. `analyze_choices`
Compare multiple options against criteria.

```
Input: "MacBook Pro, Dell XPS, ThinkPad"
Criteria: "price, performance, portability"
```

### 2. `pros_cons_analysis`
Deep-dive into a single option.

```
Input: "Remote work opportunity"
Context: "Considering career change"
```

### 3. `decision_matrix`
Weighted scoring across criteria.

```
Input: "Option A, Option B, Option C"
Output: Scoring template with weights
```

### 4. `get_recommendation`
Priority-based framework.

| Priority | Focus |
|----------|-------|
| `quick` | Speed and immediate action |
| `thorough` | Deep evaluation, long-term impact |
| `cost-effective` | Maximum ROI |
| `balanced` | Optimal trade-offs |

---

## 💬 Example Prompts

| Category | Example Prompt |
|----------|----------------|
| 🏢 Career | *"I'm choosing between three job offers at Google, Microsoft, and a startup. Help me compare them."* |
| 🏠 Personal | *"Should I buy or rent a home? What are the pros and cons?"* |
| 💻 Tech | *"Help me decide between MacBook Pro, Dell XPS, or ThinkPad X1"* |
| ✈️ Travel | *"I need to pick a vacation destination quickly - Bali, Thailand, or Japan"* |

---

## 📁 Project Structure

```
choice-index/
├── 📁 choiceindex/
│   ├── __init__.py          # Package initialization
│   ├── agent.py              # Main agent with tools
│   ├── .env                  # API configuration (gitignored)
│   └── .env.example          # Example env template
├── 📁 .venv/                 # Virtual environment (gitignored)
├── .gitignore
├── requirements.txt
└── README.md
```

---

## ⚙️ Configuration

The agent uses **Gemini 2.5 Flash** by default. Modify in `agent.py`:

```python
root_agent = Agent(
    model='gemini-2.5-flash',  # Change model here
    name='choice_finder',
    ...
)
```

### Environment Variables

| Variable | Description |
|----------|-------------|
| `GOOGLE_GENAI_USE_VERTEXAI` | Set to `0` for Google AI Studio |
| `GOOGLE_API_KEY` | Your Gemini API key |

---

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📝 License

MIT License - see [LICENSE](LICENSE) for details.

---

## 🔗 Resources

- [Google ADK Documentation](https://google.github.io/adk-docs/)
- [Google AI Studio](https://aistudio.google.com/)
- [Gemini API](https://ai.google.dev/)

---

<p align="center">
  Built with ❤️ using <a href="https://google.github.io/adk-docs/">Google ADK</a>
</p>
