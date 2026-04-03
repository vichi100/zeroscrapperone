import json
import ollama
from models import target_schema

def parse_with_schematron(content):
    """
    Uses the local Schematron LLM model via Ollama to extract specific fields.
    Accepts JSON chunks from network interception OR raw HTML/Text.
    """
    # Determine if the content is JSON or raw text/HTML
    if isinstance(content, (dict, list)):
        content_repr = f"Data: {json.dumps(content)}"
        print("--> Forwarding JSON data chunk to Schematron-3B...")
    else:
        # It's likely HTML or a raw string
        content_repr = f"HTML/Content: {content}"
        print("--> Forwarding HTML/Content to Schematron-3B...")
    
    # Send the combined schema and content to the LLM
    response = ollama.chat(
        model='Inference/Schematron:3B',
        messages=[{
            'role': 'user',
            'content': f"Schema: {json.dumps(target_schema)}\n\n{content_repr}"
        }],
        options={'temperature': 0}
    )
    
    llm_output = response['message']['content']
    
    # Try parsing the text response back to JSON dict
    try:
        # Find the first '{' and last '}' to handle LLM markdown wrapping
        start = llm_output.find('{')
        end = llm_output.rfind('}')
        if start != -1 and end != -1:
            return json.loads(llm_output[start:end+1])
        return json.loads(llm_output)
    except json.JSONDecodeError:
        return {"raw_output": llm_output}
