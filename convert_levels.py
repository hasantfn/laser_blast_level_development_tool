import json
import os

WEB_DIR = "levels"
UNITY_DIR = "levels_unity"

if not os.path.exists(UNITY_DIR):
    os.makedirs(UNITY_DIR)

# Mapping constants
# 0 = Empty
# 1 = Goal
# 2 = Glass
# 3 = SteelWall
# 4 = TNT
# 5 = Prism
# 6 = MS (/) -> Mirror_SW_NE
# 7 = MB (\) -> Mirror_NE_SW
# 8 = Arrow Up (0)
# 9 = Arrow Down (180)
# 10 = Arrow Left (90)
# 11 = Arrow Right (-90)

def element_to_block(val, col, row, total_rows):
    x = col
    y = (total_rows - 1) - row
    
    mapping = {
        1: ("Goal", 0),
        2: ("Glass", 0),
        3: ("SteelWall", 0),
        4: ("TNT", 0),
        5: ("Prism", 0),
        6: ("Mirror_SW_NE", 0),
        7: ("Mirror_NE_SW", 0),
        8: ("Arrow", 0),
        9: ("Arrow", 180),
        10: ("Arrow", 90),
        11: ("Arrow", -90)
    }
    
    if val in mapping:
        t, r = mapping[val]
        return {"x": x, "y": y, "type": t, "rotation": r}
    return None

for filename in os.listdir(WEB_DIR):
    if filename.startswith("level_") and filename.endswith(".json"):
        filepath = os.path.join(WEB_DIR, filename)
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
        
        rows = data.get("rows", 12)
        cols = data.get("cols", 9)
        grid = data.get("map", [])
        
        blocks = []
        for r_idx, row_arr in enumerate(grid):
            for c_idx, val in enumerate(row_arr):
                block = element_to_block(val, c_idx, r_idx, rows)
                if block:
                    blocks.append(block)
        
        unity_data = {
            "levelId": data.get("id"),
            "levelName": data.get("name", ""),
            "subtitle": data.get("subtitle", ""),
            "difficulty": data.get("difficulty", 1),
            "energy": data.get("energy", 1),
            "cols": cols,
            "rows": rows,
            "blocks": blocks
        }
        
        out_path = os.path.join(UNITY_DIR, f"Unity_{filename}")
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(unity_data, f, indent=2, ensure_ascii=False)

print("Conversion complete!")
