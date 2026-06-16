import os
from jinja2 import Environment, FileSystemLoader
# Importing the function we wrote earlier to get simulated data
from data_fetcher import get_shift_data 

def generate_markdown_report():
    """
    Reads the data and the template, then generates the final Markdown report.
    """
    # 1. Setup Jinja2 Environment
    # We tell Jinja2 to look for templates in the 'templates' folder at the root of the project
    template_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'templates')
    env = Environment(loader=FileSystemLoader(template_dir))
    
    try:
        # Load the specific template file
        template = env.get_template('shift_report_template.md')
    except Exception as e:
        print(f"Error loading template: {e}")
        return

    # 2. Get the industrial data
    print("Fetching shift data...")
    shift_data = get_shift_data()

    # 3. Render the template with the data
    print("Rendering report template...")
    # We pass the dictionary keys directly into the template
    rendered_content = template.render(
        shift_info=shift_data['shift_info'],
        equipment=shift_data['equipment'],
        punch_list=shift_data['punch_list']
    )

    # 4. Save the generated report to a file
    # Ensure the 'output' directory exists at the root of the project
    output_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'output')
    os.makedirs(output_dir, exist_ok=True)
    
    # Create a unique filename based on the current date
    filename = f"shift_report_{shift_data['shift_info']['date']}.md"
    filepath = os.path.join(output_dir, filename)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(rendered_content)

    print(f"\n✅ Success! Report generated and saved to: {filepath}")

if __name__ == "__main__":
    print("--- Starting Automation Script ---")
    generate_markdown_report()