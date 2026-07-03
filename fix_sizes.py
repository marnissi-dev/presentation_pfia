import re

with open("index.html", "r") as f:
    content = f.read()

# 1. Update Tailwind Config to increase all base font sizes significantly
tailwind_config_old = """        tailwind.config = {
            darkMode: 'class',
            theme: {
                extend: {"""

tailwind_config_new = """        tailwind.config = {
            darkMode: 'class',
            theme: {
                extend: {
                    fontSize: {
                        'xs': '1rem',      // 16px
                        'sm': '1.125rem',  // 18px
                        'base': '1.25rem', // 20px
                        'lg': '1.5rem',    // 24px
                        'xl': '1.75rem',   // 28px
                        '2xl': '2rem',     // 32px
                        '3xl': '2.5rem',   // 40px
                        '4xl': '3rem',     // 48px
                        '5xl': '4rem',     // 64px
                        '6xl': '5rem',     // 80px
                        '7xl': '6rem',     // 96px
                    },"""

content = content.replace(tailwind_config_old, tailwind_config_new)

# 2. Increase hardcoded arbitrary sizes
content = content.replace("text-[8px]", "text-[12px]")
content = content.replace("text-[9px]", "text-[14px]")
content = content.replace("text-[10px]", "text-[16px]")
content = content.replace("text-[11px]", "text-[18px]")

# 3. Increase container widths to use more space
content = content.replace("max-w-4xl", "max-w-6xl")
content = content.replace("max-w-6xl", "max-w-7xl")
content = content.replace("max-w-lg", "max-w-3xl")
content = content.replace("max-w-2xl", "max-w-4xl")
content = content.replace("max-w-3xl", "max-w-5xl")

# 4. Increase specific heights and paddings
content = content.replace("h-40", "h-52")
content = content.replace("h-56", "h-72")
content = content.replace("h-72", "h-[22rem]")
content = content.replace("h-80", "h-[28rem]")
content = content.replace("h-[160px]", "h-[260px]")
content = content.replace("max-h-[160px]", "max-h-[260px]")

# 5. Increase specific SVG sizes
content = content.replace("w-32 h-32", "w-48 h-48")
content = content.replace("w-36 h-36", "w-56 h-56")

# 6. Increase gaps to match bigger elements
content = content.replace("gap-2", "gap-4")
content = content.replace("gap-3", "gap-5")
content = content.replace("gap-4", "gap-6")

# 7. Make padding slightly bigger for breathing room
content = content.replace("p-2", "p-3")
content = content.replace("p-3", "p-4")
content = content.replace("p-4", "p-6")
content = content.replace("p-5", "p-6")
content = content.replace("p-6", "p-8")

with open("index.html", "w") as f:
    f.write(content)

