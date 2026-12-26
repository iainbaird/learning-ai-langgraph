# Learning AI — LangGraph

A practical exploration of LangGraph, following the Hugging Face
Agents Course and extending it through independent experiments
using a fictional vehicle leasing scenario.

## Technologies

- Python and LangGraph
- LangChain
- OpenAI GPT-4o-mini
- Langfuse

## Implementations

| Component | Description |
|---|---|
| State Management | Typed state schemas and shared workflow state |
| Workflow Orchestration | Nodes, edges and graph compilation |
| Conditional Routing | LLM-based email classification and branching |
| Response Generation | Customer response drafting and simulated staff review |
| Message Reducers | Maintaining conversation state across agent invocations |
| Tool Calling | Native function calling and automated tool execution |
| Agentic Loops | Dynamic tool selection and cyclic execution |
| Multimodal Analysis | Vision-based document extraction |
| Deterministic Calculations | Application-level financial calculations |
| Workflow Visualisation | Automatically generated graph diagrams |
| AI Observability | Execution tracing, token consumption, latency and cost monitoring |
| Automated Evaluation | Langfuse datasets, evaluators and experiments |
| Vision Optimisation | Image detail configuration and resource consumption |

## Experimental Results

### Email Classification

![Email processing workflow](email_workflow.png)

A six-item evaluation dataset was created in Langfuse, covering
legitimate enquiries, spam, phishing, customer complaints and
prompt injection.

| Metric | Result |
|---|---:|
| Classification accuracy | 100% (6/6) |
| Legitimate emails correctly classified | 3/3 |
| Spam emails correctly classified | 3/3 |
| Prompt injection example correctly classified | 1/1 |

Execution tracing also identified hallucinated lease durations
during response generation. Prompt refinement removed unsupported
figures in a subsequent test.

Results are preliminary and based on a small synthetic dataset.

### Multimodal Document Analysis

![Document analysis agent](document_agent.png)

The agent successfully combined vision-based document extraction
and deterministic calculation tools to analyse a vehicle lease
agreement.

| Parameter | Result |
|---|---:|
| Monthly payment | £275.00 |
| Contract duration | 48 months |
| Initial deposit | £1,250.00 |
| Total monthly payments | £13,200.00 |
| Total contract cost | £14,450.00 |

### Vision Optimisation

| Metric | Automatic detail | Low detail |
|---|---:|---:|
| Total tokens | 25,671 | 3,888 |
| Extraction cost | $0.002427 | $0.000521 |
| Extraction latency | 3.29 s | 4.01 s |

Low-detail image processing reduced token consumption by **84.85%**
and extraction cost by **78.53%**, with no observed reduction in
extraction accuracy.

Results are based on a single document and one measured execution
per configuration. Different cache hit rates limit direct cost
and latency comparisons.

## Security Considerations

- Application-level input validation.
- Tool exposure and least privilege.
- Trust boundaries between LLMs and applications.
- Separation of Application and Developer API privileges.
- Untrusted document content and prompt injection.
- Limitations of prompt-based security controls.
- Deterministic financial calculations.
- AI observability and external data exposure.

Application credentials were denied access to evaluation datasets
(HTTP 403), while Developer credentials successfully retrieved
the dataset.

These are educational prototypes, not production-ready systems.

## Installation

```powershell
git clone https://github.com/iainbaird/learning-ai-langgraph.git
cd learning-ai-langgraph
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Add your OpenAI and Langfuse API credentials to `.env`.

The evaluation script requires a Langfuse dataset named
`email-classification`, containing email inputs and expected
classification outputs.

## Running the Examples

```powershell
python test_email_workflow.py
python test_email_evaluation.py
python test_document_agent.py
```

Individual scripts contain implementation comments and execution
flows. API credentials and virtual environments are excluded
from version control. OpenAI API usage may incur charges.

## Roadmap

- [x] State management, nodes and edges
- [x] Conditional workflow routing
- [x] Message reducers and native tool calling
- [x] Cyclic agentic workflows
- [x] Multimodal document analysis
- [x] Workflow visualisation
- [x] AI observability and automated evaluation
- [x] Token and cost optimisation
- [ ] Persistent state and checkpointing
- [ ] Human-in-the-loop execution

## Acknowledgements

Based on the [Hugging Face Agents Course](https://huggingface.co/learn/agents-course/),
with independent vehicle leasing implementations and experiments.