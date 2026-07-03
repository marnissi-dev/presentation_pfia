import re

# Copy original file content
with open("/home/amine/Downloads/pr_sentation_scientifique_architecture_ros (1).html", "r") as f:
    content = f.read()

# 1. Update Tailwind Config to increase all base font sizes MODERATELY
tailwind_config_old = """        tailwind.config = {
            darkMode: 'class',
            theme: {
                extend: {"""

tailwind_config_new = """        tailwind.config = {
            darkMode: 'class',
            theme: {
                extend: {
                    fontSize: {
                        'xs': '0.85rem',     // 13.6px (original ~12px)
                        'sm': '0.95rem',     // 15.2px (original ~14px)
                        'base': '1.1rem',    // 17.6px (original 16px)
                        'lg': '1.25rem',     // 20px (original 18px)
                        'xl': '1.4rem',      // 22.4px (original 20px)
                        '2xl': '1.75rem',    // 28px (original 24px)
                        '3xl': '2.1rem',     // 33.6px (original 30px)
                        '4xl': '2.5rem',     // 40px (original 36px)
                        '5xl': '3.2rem',     // 51.2px (original 48px)
                        '6xl': '4.2rem',     // 67.2px (original 60px)
                    },"""

content = content.replace(tailwind_config_old, tailwind_config_new)

# 2. Moderately increase hardcoded arbitrary sizes
content = content.replace("text-[8px]", "text-[10px]")
content = content.replace("text-[9px]", "text-[11px]")
content = content.replace("text-[10px]", "text-[12px]")
content = content.replace("text-[11px]", "text-[13px]")

# 3. Increase container widths slightly
content = content.replace("max-w-4xl", "max-w-5xl")
content = content.replace("max-w-6xl", "max-w-7xl")
content = content.replace("max-w-lg", "max-w-xl")

# 4. Moderately increase specific heights
content = content.replace("h-40", "h-48")
content = content.replace("h-56", "h-64")
content = content.replace("h-72", "h-[20rem]")
content = content.replace("h-80", "h-[24rem]")
content = content.replace("max-h-[160px]", "max-h-[200px]")

# 5. Increase specific SVG sizes moderately
content = content.replace("w-32 h-32", "w-40 h-40")
content = content.replace("w-36 h-36", "w-48 h-48")

with open("index.html", "w") as f:
    f.write(content)

