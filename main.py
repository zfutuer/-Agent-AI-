
from src.agents.agents import planner, grader, analyzer, tutor
from src.rag.vector_store import search
from src.tools.code_runner import run

q = "Explain Fourier Transform"
a = "Convert to frequency"

print(planner(q))
print(grader(q,a))
print(analyzer(a))

ctx = search(q)
print(ctx)

print(tutor(q, ctx))
print(run("print(2+2)"))
