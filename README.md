
# 🧠 NEXUS AI – Advanced Text Intelligence Engine

<p align="center">
  <b>An Automated Text Analysis & Intelligence Reporting System</b><br>
  Built with Python, n8n and JavaScript
</p>

---

## 🚀 Project Overview

**NEXUS AI – Advanced Text Intelligence Engine** is an automated text analysis system that extracts meaningful insights from text using Python and n8n workflow automation.

The system receives text input through an n8n workflow, sends it to a locally hosted Python REST API, performs multiple text analysis operations, and returns a structured intelligence report.

This project is part of my **n8n Automation Learning Journey – Day 10**.

## ✨ Key Features

- 📊 **Text Statistics** – Calculates total words, characters, sentences and paragraphs.
- 🔑 **Keyword Extraction** – Identifies frequently occurring and important keywords.
- 😊 **Sentiment Analysis** – Classifies text as Positive, Negative or Neutral.
- 📖 **Readability Analysis** – Calculates Flesch Reading Ease and reading-level category.
- ⏱️ **Reading Time Estimation** – Estimates the time required to read the text.
- 🧮 **Lexical Diversity** – Measures the variety of unique words.
- ⚡ **Processing Performance** – Measures text-processing time.
- 📄 **Automated Report Generation** – Generates a structured report using n8n.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend text analysis engine |
| n8n | Workflow automation |
| JavaScript | Report generation |
| HTTP REST API | Backend communication |
| JSON | Data exchange |

**Built using free and locally running tools. No paid APIs required.**

## 🏗️ System Architecture

```text
             USER INPUT
                 |
                 v
          n8n Manual Trigger
                 |
                 v
             Edit Fields
             (Input Text)
                 |
                 v
           HTTP Request
                 |
                 v
          Python REST API
           (Port 8766)
                 |
                 v
       Text Intelligence Engine
                 |
                 v
           JSON Response
                 |
                 v
            n8n Code Node
                 |
                 v
        Formatted Analysis Report
                 |
                 v
             FINAL OUTPUT
```

## 📂 Project Structure

```text
NEXUS-AI-Text-Intelligence/
│
├── text_analyzer.py
│
├── README.md
│
└── screenshots/
    ├── workflow.png
    └── output.png
```

## ⚙️ Installation & Setup

### Prerequisites

- Python 3.9 or above
- n8n (self-hosted)
- Node.js (if required for your n8n installation)
- Web browser

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/NEXUS-AI-Text-Intelligence.git
```

### 2. Navigate to the Project Folder

```bash
cd NEXUS-AI-Text-Intelligence
```

### 3. Start the Python Server

```bash
python text_analyzer.py
```

The Python server starts locally at:

```text
http://127.0.0.1:8766
```

No external Python packages are required. The backend uses Python standard-library modules.

### 4. Check Server Health

Open the following URL in your browser:

```text
http://127.0.0.1:8766/health
```

This endpoint checks whether the Python server is running.

## 🔗 API Documentation

The project provides two REST API endpoints.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Checks server availability |
| POST | `/analyze` | Analyzes the submitted text |

### Sample API Request

**Endpoint:**

```text
http://127.0.0.1:8766/analyze
```

**Method:** `POST`

**JSON Body:**

```json
{
  "text": "Python is amazing and automation is exciting."
}
```

The API returns a JSON response containing text statistics, reading analytics, keyword analysis, sentiment analysis and processing performance.

## 🔄 n8n Workflow Configuration

Create a new workflow named:

**DAY 10 - NEXUS AI Text Intelligence**

### Workflow Nodes

| No. | Node | Function |
|---|---|---|
| 1 | Manual Trigger | Starts the workflow |
| 2 | Edit Fields | Provides the input text |
| 3 | HTTP Request | Sends text to the Python API |
| 4 | Code Node | Formats the analysis report |

### HTTP Request Configuration

| Setting | Value |
|---|---|
| Method | POST |
| URL | `http://127.0.0.1:8766/analyze` |
| Body Content Type | JSON |
| Body Parameter | `text` |
| Value | `{{$json.text}}` |

**Important:** Enter the text value using Expression mode in n8n.

### Code Node

The Code node reads the API response and generates a formatted intelligence report containing:

- Basic Statistics
- Reading Analytics
- Sentiment Analysis
- Top Keywords
- Processing Performance

## 📊 Sample Input

```text
Artificial Intelligence is amazing.
Python is powerful.
I enjoy building automation projects.
Learning new technologies is exciting and productive.
```

## 📈 Sample Output

```text
========================================
       NEXUS AI TEXT INTELLIGENCE
========================================

[ BASIC STATISTICS ]

Total Words       : 19
Total Characters  : 147
Unique Words      : 17
Sentences         : 4
Paragraphs        : 1
Lexical Diversity : 0.895

[ READING ANALYTICS ]

Reading Time      : 1 min
Reading Level     : Very Difficult
Readability Score : 6.1

[ SENTIMENT ANALYSIS ]

Sentiment         : Positive
Sentiment Score   : 3

[ TOP KEYWORDS ]

1. artificial
2. intelligence
3. amazing
4. python
5. powerful

[ PROCESSING PERFORMANCE ]

Processing Time   : 0.207 ms
Engine Version    : 1.0

========================================
          ANALYSIS COMPLETED
========================================
```

*Sample output from a test run. Actual results and processing time may vary depending on the input and system.*

## 🧠 How It Works

1. The user enters text into the n8n workflow.
2. The Manual Trigger starts the automation.
3. The Edit Fields node prepares the input.
4. The HTTP Request node sends the text to the Python REST API.
5. The Python engine processes the text.
6. The API returns the analysis as JSON.
7. The JavaScript Code node extracts and formats the results.
8. n8n displays the final intelligence report.

## 🔍 Analysis Modules

### 1. Basic Statistics
Calculates:
- Total words
- Total characters
- Characters without spaces
- Total sentences
- Total paragraphs
- Unique words
- Average word length
- Lexical diversity

### 2. Reading Analytics
Calculates:
- Estimated reading time
- Flesch Reading Ease score
- Reading-level category

### 3. Keyword Analysis
Identifies:
- Top keywords
- Most common words
- Word frequency

### 4. Sentiment Analysis
Identifies:
- Positive words
- Negative words
- Sentiment score
- Overall sentiment label

### 5. Performance Analysis
Measures:
- Text-processing time
- Engine version
- Analysis metadata

## ⚠️ Limitations

- Sentiment analysis uses a predefined dictionary rather than a trained NLP model.
- Readability scoring is primarily designed for English text.
- Keyword extraction uses frequency-based filtering.
- The system may not understand sarcasm, context or complex language meaning.
- Reading-level scores are estimates, not formal assessments.

## 🔮 Future Enhancements

- Integration with local LLMs using Ollama.
- PDF and DOCX text extraction.
- Multilingual text analysis.
- Interactive analytics dashboard.
- Automatic text summarization.
- Topic classification.
- Advanced NLP capabilities.

## 🎯 Key Learnings

Through this project, I explored:

- Python backend development.
- REST API development and integration.
- n8n workflow automation.
- HTTP request and JSON handling.
- Text processing and analytics.
- Basic sentiment analysis.
- Keyword extraction.
- JavaScript-based report generation.
- Connecting Python applications with automation workflows.

## 📸 Project Screenshots

Add your screenshots to the `screenshots` folder and update the filenames below.

### n8n Workflow

![NEXUS AI Workflow](screenshots/workflow.png)

### Analysis Output

![NEXUS AI Output](screenshots/output.png)

## 👨‍💻 Learning Journey

**Day 10 – NEXUS AI: Advanced Text Intelligence Engine**

Another step forward in my automation journey, exploring how Python backend services and n8n workflows can work together to build useful intelligence systems.

**Learn by Building. Automate with Intelligence.**

---

## ⭐ Support

If you find this project interesting, consider giving this repository a ⭐ on GitHub!

## 🏷️ Tags

`Python` `n8n` `JavaScript` `Automation` `TextAnalytics` `NLP` `RESTAPI` `JSON` `NEXUSAI` `LearningByBuilding` `100DaysOfCode`
