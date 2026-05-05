import anthropic
import json

client = anthropic.Anthropic()

def summarise_case(case_text: str) -> dict:
    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=300,
        messages=[
            {
                "role": "user",
                "content": f"""You are a clinical assistant. Summarise the following skin condition case report into structured JSON with exactly these fields:
- condition: the name of the condition
- severity: low / medium / high
- recommended_action: one sentence

Case report:
{case_text}

Reply with valid JSON only. No explanation, no markdown."""
            }
        ]
    )
    raw = response.content[0].text
    print("DEBUG:", repr(raw))
    if raw.startswith("```"):
        raw = raw.split("\n", 1)[1]
        raw = raw.rsplit("```", 1)[0]
    raw = raw.strip()
    return json.loads(raw)


case = """
A 45-year-old male presents with an asymmetric dark lesion on his upper back,
approximately 8mm in diameter. The lesion has irregular borders and uneven
pigmentation ranging from brown to black. The patient reports the lesion has
grown over the past 3 months. No family history of melanoma.
"""

result = summarise_case(case)
print(json.dumps(result, indent=2))