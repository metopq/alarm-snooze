import os
LINE='Fifth snooze? Bold of you to book a 9am meeting, then negotiate with a blanket like it is your manager.'
out=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
os.makedirs(out,exist_ok=True)
open(os.path.join(out,"entry.txt"),"w").write(LINE+"\n")
print(LINE)
