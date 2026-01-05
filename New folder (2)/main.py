from js import document
from pyscript import Element

score = float(element("score1").element.value)
score1 = float(element("score2").element.value)
def avg (score1 + score2 / 2)
def compute_average(event=None):
if avg>=50:
    print("passed")
else:
    print("failed")

document.getElementById("compute-btn").addEventListener("click", compute_average)