import matplotlib.pyplot as plt
import requests

url = "http://localhost:8000/api/scores"

try:
    r = requests.get(url, timeout=10)
    r.raise_for_status()
except requests.RequestException as e:
    raise SystemExit(f"could not reach {url} - is the server running? ({e})")
 
names = []
scores = []
for s in r.json()["students"]:
    if s.get("score") is None:
        print(f"skipping {s['name']} - no score recorded")
        continue
    names.append(s["name"]) 
    scores.append(float(s["score"])) 
if not scores: 
    raise SystemExit("no scores to average") 

avg = sum(scores) / len(scores)
print(f"\n{len(scores)} students, average {avg:.2f}\n") 
for n, s in zip(names, scores): 
    print(f"  {n:<12} {s:>5.0f}   {'above' if s >= avg else 'below'}") 

fig, ax = plt.subplots(figsize=(9, 5)) 
bars = ax.bar(names, scores, color="#4878a8") 
ax.bar_label(bars, fmt="%.0f", padding=2, fontsize=9) 
ax.axhline(avg, color="#c0392b", linestyle="--", label=f"average = {avg:.1f}") 
ax.set_xlabel("Student") 
ax.set_ylabel("Score (out of 100)") 
ax.set_title("Test scores") 
ax.set_ylim(0, 105)
ax.legend()

plt.xticks(rotation=30, ha="right") 
plt.tight_layout() 
plt.savefig("scores.png", dpi=150) 
print("chart written to scores.png") 

