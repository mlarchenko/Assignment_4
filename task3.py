experiments_data = [
{"method": "Euler", "iteration": 1, "error": 0.15,
"time_ms": 1.2},
{"method": "Runge-Kutta", "iteration": 1, "error": 0.01,
"time_ms": 3.5},
{"method": "Euler", "iteration": 2, "error": 0.18,
"time_ms": 1.3},
{"method": "Runge-Kutta", "iteration": 2, "error": 0.008,
"time_ms": 3.6},
{"method": "Euler", "iteration": 3, "error": 0.22,
"time_ms": 1.2},
{"method": "Newton", "iteration": 1, "error": 0.05,
"time_ms": 2.1}
]

def max_error(data, name):
    er_list = []
    for d in range(len(data)):
        if data[d]["method"] == name:
            er_list.append(data[d]["error"])
    return max(er_list)
def total_time_ms(data, name):
    tot = 0
    for d in range(len(data)):
        if data[d]["method"] == name:
            tot += data[d]["time_ms"]
    return tot
def iters(data, name):
    tot_iters = 0
    for d in range(len(data)):
        if data[d]["method"] == name:
            tot_iters += 1
    return tot_iters
# def analyze_methods(data):
print(iters(experiments_data, "Euler"))

