import json
from parser import parse_with_schematron

def test_html_parsing():
    html_file_path = "/Users/vichi/Documents/workspace/zeroscrapperone/nbresult.html"
    output_file_path = "/Users/vichi/Documents/workspace/zeroscrapperone/data.txt"
    
    print(f"Reading {html_file_path}...")
    with open(html_file_path, "r", encoding="utf-8") as f:
        html_content = f.read()
    
    print("Extracting full property list from HTML script tags...")
    
    start_tag = 'listPageProperties":'
    start_idx = html_content.find(start_tag)
    
    if start_idx == -1:
        print("Could not find property listings array in the HTML.")
        return

    start_idx = html_content.find('[', start_idx)
    
    bracket_count = 0
    end_idx = -1
    for i in range(start_idx, len(html_content)):
        if html_content[i] == '[':
            bracket_count += 1
        elif html_content[i] == ']':
            bracket_count -= 1
            if bracket_count == 0:
                end_idx = i + 1
                break
    
    if end_idx == -1:
        print("Could not find the end of the properties array.")
        return

    json_str = html_content[start_idx : end_idx]
    
    try:
        properties = json.loads(json_str)
        count = len(properties)
        print(f"✅ Success! Found {count} property listings in the file.")
        
        parsed_results = []
        print(f"Parsing ALL {count} properties with LLM (Ollama/Schematron-3B)...")
        
        for i, prop in enumerate(properties):
            print(f"--> [{i+1}/{count}] Parsing property...")
            # We pass the raw property object to the parser
            res = parse_with_schematron(prop)
            parsed_results.append(res)
            
        print(f"Writing {len(parsed_results)} results to {output_file_path}...")
        with open(output_file_path, "w", encoding="utf-8") as out_f:
            json.dump(parsed_results, out_f, indent=2)
        
        print(f"\n🏁 DONE! Successfully saved {count} parsed properties to {output_file_path}.")

    except Exception as e:
        print(f"Error processing JSON: {e}")

if __name__ == "__main__":
    test_html_parsing()
