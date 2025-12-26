import pandas as pd

excel_path = r"C:\Users\Amar\Desktop\gopaldska\DSKA GUJRANWALA COMPLETE BAHI-1.xlsx"
column_name = "Image No"   # Excel में image column का exact नाम

df = pd.read_excel(excel_path)

missing = []

for i in range(len(df) - 1):
    current = df[column_name].iloc[i]
    next_val = df[column_name].iloc[i + 1]

    try:
        curr_num = int(current[-5:])      # IMAGE00012 → 00012 → 12
        next_num = int(next_val[-5:])
    except:
        continue

    if next_num != curr_num + 1:
        missing_number = curr_num + 1
        missing.append(f"IMAGE{missing_number:05d}")

if missing:
    print("\n❌ Missing image numbers:")
    for m in missing:
        print(m)
else:
    print("\n🔥 No missing — Sequence perfect!")

