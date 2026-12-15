"""AI Map Skills Practice Trainer."""
import math
from dataclasses import dataclass
@dataclass
class Place:
    name: str; east_km: float; north_km: float; lat: float; lon: float
class MapTrainer:
    def __init__(self,scale_denominator=50000): self.scale=scale_denominator
    def map_to_real_km(self,map_cm): return map_cm*self.scale/100000
    def real_to_map_cm(self,real_km): return real_km*100000/self.scale
    def distance_km(self,a,b): return math.hypot(b.east_km-a.east_km,b.north_km-a.north_km)
    def bearing_deg(self,a,b):
        dx=b.east_km-a.east_km; dy=b.north_km-a.north_km
        return round((math.degrees(math.atan2(dx,dy))+360)%360,1)
    def compass_point(self,bearing):
        return ["N","NE","E","SE","S","SW","W","NW"][int((bearing+22.5)//45)%8]
    def grid_reference(self,place): return f"{int(place.east_km):02d}{int(place.north_km):02d}"
    def lat_lon_gap(self,a,b): return round(abs(b.lat-a.lat),2),round(abs(b.lon-a.lon),2)
    def nearest(self,origin,places):
        return min((p for p in places if p is not origin),key=lambda p:self.distance_km(origin,p))
    def practice_questions(self,places):
        a,b=places[0],places[1]; br=self.bearing_deg(a,b)
        return [
          (f"On a 1:{self.scale} map, 4 cm represents how many km?",f"{self.map_to_real_km(4):g} km"),
          (f"Straight-line distance {a.name} to {b.name}?",f"{self.distance_km(a,b):.1f} km"),
          (f"Bearing of {b.name} from {a.name}?",f"{br} degrees ({self.compass_point(br)})"),
          (f"4-figure grid reference of {b.name}?",self.grid_reference(b))]
if __name__=="__main__":
    trainer=MapTrainer(50000)
    places=[Place("School",12,34,23.67,73.85),Place("Library",15,38,23.70,73.88),
            Place("Market",9,30,23.64,73.82),Place("Station",20,34,23.67,73.93)]
    print("=== AI Map Skills Practice Trainer ===")
    print(f"Scale 1:{trainer.scale}: 1 cm = {trainer.map_to_real_km(1):g} km")
    for p in places: print(f"{p.name}: grid {trainer.grid_reference(p)}, lat {p.lat}, lon {p.lon}")
    print("\nPractice questions:")
    for i,(q,ans) in enumerate(trainer.practice_questions(places),1):
        print(f"Q{i}. {q}\n    Answer: {ans}")
    a,b=places[0],places[3]
    print(f"\n{a.name} -> {b.name}: {trainer.distance_km(a,b):.1f} km, bearing {trainer.bearing_deg(a,b)} "
          f"({trainer.compass_point(trainer.bearing_deg(a,b))}), map {trainer.real_to_map_cm(trainer.distance_km(a,b)):.1f} cm")
    print("Nearest to School:",trainer.nearest(a,places).name)
    print("Lat/lon gap School-Station:",trainer.lat_lon_gap(a,b))

# ---------------------------------------------------------------------------
# Learning notes
# ---------------------------------------------------------------------------
# This project is intentionally pure standard-library Python so it runs
# anywhere with Python 3.x and no pip installs.
#
# Ideas to extend it:
#   1. Replace the built-in demo data with your own school examples.
#   2. Add input() prompts to turn the demo into an interactive tool.
#   3. Save results to a text or JSON file for revision notes.
#   4. Add unit tests for the core calculation / logic functions.
#   5. Build a small menu that lets the user choose a mode.
#
# Concepts practised here:
#   - Classes and dataclasses for clean data modelling
#   - Functions with a single clear responsibility
#   - List/dict comprehensions and formatted string output
#   - Deterministic demo data so output is reproducible
#
#
# Study tip: read the code top to bottom once, then change one
# demo value and predict the new output before running it again.
# Predicting output is one of the fastest ways to learn Python.
#
# Common beginner mistakes to watch for:
#   - Forgetting a colon after def / class / if / for lines
#   - Mixing tabs and spaces for indentation
#   - Using a variable before assigning it a value
#   - Forgetting parentheses when calling a function
#
# If you get an error, read the last line of the traceback first:
# it names the error type, and the line number points to the cause.
# Fix one error at a time and re-run after each small change.
#
# Keep experimenting - small daily projects build real skill.
# Author: Shabd Vyas - AI Engineer (https://shabdvyas.in)
# ---------------------------------------------------------------------------
