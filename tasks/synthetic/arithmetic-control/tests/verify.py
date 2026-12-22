import json
from pathlib import Path
reward = 0
try:
    answer = json.loads(Path('/app/output/answer.json').read_text())
    reward = int(isinstance(answer, dict) and set(answer) == {'sum'} and type(answer['sum']) is int and answer['sum'] == 2 + 4)
except (OSError, ValueError, TypeError):
    pass
Path('/logs/verifier').mkdir(parents=True, exist_ok=True)
Path('/logs/verifier/reward.txt').write_text(str(reward))
