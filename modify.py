import re

with open("pr_sentation_scientifique_architecture_ros (1).html", "r") as f:
    content = f.read()

# Increase max-widths
content = content.replace("max-w-4xl", "max-w-6xl")
content = content.replace("max-w-6xl", "max-w-7xl")
content = content.replace("max-w-lg", "max-w-2xl")
content = content.replace("max-w-2xl", "max-w-4xl")
content = content.replace("max-w-3xl", "max-w-5xl")

# Increase arbitrary font sizes
content = content.replace("text-[8px]", "text-[12px]")
content = content.replace("text-[9px]", "text-[14px]")
content = content.replace("text-[10px]", "text-[15px]")
content = content.replace("text-[11px]", "text-[16px]")

# Increase tailwind text sizes
content = content.replace("text-xs ", "text-sm ")
content = content.replace("text-sm ", "text-base ")
content = content.replace("text-base ", "text-lg ")
content = content.replace("text-lg ", "text-xl ")
content = content.replace("text-xl ", "text-2xl ")
content = content.replace("text-2xl ", "text-3xl ")
content = content.replace("text-3xl ", "text-4xl ")
content = content.replace("text-5xl ", "text-6xl ")
content = content.replace("text-6xl ", "text-7xl ")

content = content.replace("text-xs\"", "text-sm\"")
content = content.replace("text-sm\"", "text-base\"")
content = content.replace("text-base\"", "text-lg\"")
content = content.replace("text-lg\"", "text-xl\"")
content = content.replace("text-xl\"", "text-2xl\"")

# Increase heights
content = content.replace("h-40", "h-48")
content = content.replace("h-56", "h-64")
content = content.replace("h-72", "h-80")
content = content.replace("h-80", "h-96")

# Increase SVG widths and heights
content = content.replace("w-32 h-32", "w-48 h-48")
content = content.replace("w-36 h-36", "w-56 h-56")
content = content.replace("max-h-[160px]", "max-h-[220px]")

# Increase padding/margins
content = content.replace("p-2 ", "p-3 ")
content = content.replace("p-3 ", "p-4 ")
content = content.replace("p-4 ", "p-6 ")
content = content.replace("p-5 ", "p-6 ")
content = content.replace("p-6 ", "p-8 ")
content = content.replace("py-2 ", "py-4 ")
content = content.replace("py-4 ", "py-6 ")
content = content.replace("gap-2", "gap-4")
content = content.replace("gap-3", "gap-5")
content = content.replace("gap-4", "gap-6")
content = content.replace("gap-6", "gap-8")

with open("pr_sentation_scientifique_architecture_ros (1).html", "w") as f:
    f.write(content)

