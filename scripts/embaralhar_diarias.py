import json
import random
from pathlib import Path


MISSIONS_FILE = Path(__file__).resolve().parents[1] / "missoes.json"


def main():
    data = json.loads(MISSIONS_FILE.read_text(encoding="utf-8"))
    missions = data.get("diarias")

    if not isinstance(missions, list) or len(missions) < 2:
        raise ValueError('"diarias" precisa ser uma lista com pelo menos 2 itens')

    for mission in missions:
        if not isinstance(mission, list) or len(mission) != 6:
            raise ValueError("Cada missão deve seguir o formato [id, nome, descrição, medida, meta, XP]")
        if any(isinstance(value, bool) or not isinstance(value, int) or not 1 <= value <= 60
               for value in mission[4:6]):
            raise ValueError("Meta e XP devem ser inteiros entre 1 e 60")

    original_order = missions[:]
    random.shuffle(missions)
    if missions == original_order:
        missions.append(missions.pop(0))

    data["diarias"] = missions
    MISSIONS_FILE.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
