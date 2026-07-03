import re
import sys

log_file = "/home/amine/.gemini/antigravity/brain/99f1ac80-041b-44d6-b835-25ad27e3e748/.system_generated/logs/overview.txt"
with open(log_file, "r") as f:
    logs = f.read()

# We need to extract the view_file outputs.
# The lines are prefixed with numbers like "1: <!DOCTYPE html>"
lines = []

for block in logs.split("The following code has been modified to include a line number before every line"):
    if "The above content does NOT show" in block:
        code = block.split("The above content does NOT show")[0]
    else:
        code = block
        
    for line in code.split("\n"):
        match = re.match(r"^(\d+):\s(.*)", line)
        if match:
            line_num = int(match.group(1))
            line_content = match.group(2)
            lines.append((line_num, line_content))

# Deduplicate and sort
lines = sorted(list(set(lines)), key=lambda x: x[0])
with open("index.html", "w") as f:
    for _, content in lines:
        f.write(content + "\n")

