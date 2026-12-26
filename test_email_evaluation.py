# Evaluate email classification using a Langfuse dataset.

from dotenv import load_dotenv
import os
from langfuse import Langfuse
from langchain_openai import ChatOpenAI
from langfuse import Evaluation

load_dotenv()

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

def classify_email(email):
    prompt = f"""
    Classify the following email as spam or legitimate.

    Subject: {email['subject']}
    Body: {email['email_body']}

    Return only 'spam' or 'legitimate'.
    """

    response = llm.invoke(prompt)

    return response.content.strip().lower()

def classification_evaluator(*, output, expected_output, **kwargs):
    return Evaluation(
        name="classification_accuracy",
        value=int(output == expected_output["classification"])
    )

print("Developer public key loaded:",
      bool(os.getenv("LANGFUSE_EVAL_PUBLIC_KEY")))

print("Developer secret key loaded:",
      bool(os.getenv("LANGFUSE_EVAL_SECRET_KEY")))


langfuse = Langfuse(
    public_key=os.getenv("LANGFUSE_EVAL_PUBLIC_KEY"),
    secret_key=os.getenv("LANGFUSE_EVAL_SECRET_KEY"),
    base_url=os.getenv("LANGFUSE_BASE_URL")
)

dataset = langfuse.get_dataset("email-classification")

def classification_task(*, item, **kwargs):
    return classify_email(item.input)


result = dataset.run_experiment(
    name="baseline-classification",
    task=classification_task,
    evaluators=[classification_evaluator]
)

print(result.format())

langfuse.flush()

print(f"Dataset: {dataset.name}")
print(f"Number of items: {len(dataset.items)}")

# Execution flow:
# 1. Load separate Developer API credentials.
# 2. Initialise the LLM and Langfuse client.
# 3. Retrieve the evaluation dataset.
# 4. Classify each email using the LLM.
# 5. Compare predictions against expected classifications.
# 6. Record experiment results in Langfuse.
#
# Results:
# - Classification accuracy: 100% (6/6).
# - Prompt injection test correctly classified as spam.
# - Application key denied dataset access (HTTP 403).
# - Developer key successfully retrieved the dataset.
#
# Key concept:
# Automated LLM evaluation with separation of API privileges.
#
# Limitation:
# Small dataset does not establish general reliability.