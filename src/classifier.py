from prompts_loader import load_prompts
from llm import generate
from schemas import EmailResult


# Let checklist failures raise; the exam runner will catch them and mark the email as failed.
def classify_email(email_text, version="v1"):
    prompts = load_prompts(version)
    raw_text = generate(prompts.system_prompt, email_text)
    result = EmailResult.model_validate_json(raw_text)
    return result
