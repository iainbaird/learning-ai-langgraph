\# Learning AI — LangGraph



A practical exploration of LangGraph for building structured AI workflows and agentic systems, based on the Hugging Face Agents Course and adapted to a fictional vehicle leasing scenario.



The project explores workflow orchestration, dynamic tool selection, multimodal document analysis, AI observability, automated evaluation and security considerations.



\## Technologies



\- Python 3.12

\- LangGraph

\- LangChain

\- OpenAI GPT-4o-mini

\- Langfuse

\- Python-dotenv



\## Implementations



| Script | Description |

|---|---|

| `test\_email\_workflow.py` | LLM-based email classification, conditional routing and response drafting |

| `test\_email\_evaluation.py` | Automated classification evaluation using Langfuse datasets and experiments |

| `test\_document\_agent.py` | Multimodal document analysis with dynamic tool selection and deterministic financial calculations |



\## Email Processing Workflow



A structured workflow that classifies incoming customer emails, drafts responses to legitimate enquiries and flags suspected spam for review.



!\[Email workflow](email\_workflow.png)



\### Evaluation Results



A six-item evaluation dataset was created in Langfuse, covering legitimate enquiries, spam, phishing, customer complaints and prompt injection.



\- Classification accuracy: 100% (6/6).

\- Prompt injection example correctly classified as spam.

\- Hallucinated lease durations identified through execution tracing.

\- Prompt refinement eliminated unsupported financial figures in a subsequent test.



\## Multimodal Document Analysis



An agentic workflow that analyses a fictional vehicle lease agreement using vision-based text extraction and Python calculation tools.



!\[Document analysis agent](document\_agent.png)



The LLM dynamically selects tools without being supplied with the financial parameters in the user prompt.



Financial calculations are performed by Python rather than the LLM.



\### Document Analysis Results



| Parameter | Result |

|---|---:|

| Monthly payment | £275.00 |

| Contract duration | 48 months |

| Initial deposit | £1,250.00 |

| Total monthly payments | £13,200.00 |

| Total contract cost | £14,450.00 |



All contractual information was correctly extracted from the supplied document in the observed tests.



\## Vision Model Optimisation



Langfuse execution traces identified vision-based document extraction as the most expensive operation in the initial document analysis workflow.



Automatic and low-detail image processing configurations were compared.



| Metric | Automatic | Low detail |

|---|---:|---:|

| Total tokens | 25,671 | 3,888 |

| Extraction cost | $0.002427 | $0.000521 |

| Extraction latency | 3.29 s | 4.01 s |



Low-detail processing achieved:



\- \*\*84.85% reduction in token consumption.\*\*

\- \*\*78.53% reduction in document extraction cost.\*\*

\- No observed reduction in extraction accuracy.



These results are based on a single document and one measured execution per configuration. Different prompt cache hit rates limit direct cost and latency comparisons.



\## AI Observability



Langfuse is integrated to monitor:



\- LLM and tool invocations.

\- Graph execution paths.

\- Input and output token consumption.

\- Execution latency and estimated API costs.

\- Prompts, responses and tool results.

\- Automated evaluation results.



\## Security Considerations



The project explores several security principles relevant to agentic AI:



\- Separation of Application and Developer API privileges.

\- Restricted tool exposure.

\- Preliminary tool input validation.

\- Fixed document paths to restrict LLM-controlled file access.

\- Treatment of document content as untrusted input.

\- Deterministic financial calculations outside the LLM.

\- Monitoring of LLM decisions and tool execution.

\- Prompt injection and hallucination evaluation.



An Application API credential was denied dataset access (HTTP 403), while the Developer credential successfully retrieved the evaluation dataset.



These implementations are learning prototypes rather than production-ready security controls. Prompt restrictions alone do not guarantee resistance to prompt injection.



\## Setup



Create and activate a Python virtual environment:



```powershell

python -m venv .venv

.\\.venv\\Scripts\\Activate.ps1

```



Install dependencies:



```powershell

pip install -r requirements.txt

```



Copy `.env.example` to `.env` and configure the required OpenAI and Langfuse credentials.



The email evaluation script requires a Langfuse dataset named `email-classification`, containing email inputs and expected classification outputs.



Run the individual experiments:



```powershell

python test\_email\_workflow.py

python test\_email\_evaluation.py

python test\_document\_agent.py

```



\## Learning Objectives



\- \[x] State management

\- \[x] Nodes and edges

\- \[x] Conditional routing

\- \[x] Message reducers

\- \[x] Native LLM tool calling

\- \[x] Cyclic agentic execution

\- \[x] Multimodal document analysis

\- \[x] Graph visualisation

\- \[x] AI observability

\- \[x] Automated LLM evaluation

\- \[x] Token and cost optimisation



\## Reference



\[Hugging Face Agents Course — LangGraph](https://huggingface.co/learn/agents-course/en/unit2/langgraph/introduction)



All vehicle leasing documents and customer data used in this project are fictional and intended solely for educational purposes.

