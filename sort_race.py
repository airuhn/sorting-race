import tkinter as tk
from tkinter import ttk, messagebox

from sorting import ALGORITHMS, DATA_TYPES, COMPLEXITY, make_data, run_algorithm

BG = "#0F0F27"
BAR = "#89b4fa"        # normal bar
COMPARE = "#f1d494"    # being compared
SWAP = "#eb6289"       # swapped / written
DONE = "#95e08e"       # finished

# speed level 1-10 -> (delay in milliseconds, steps per tick)
SPEEDS = [(250, 1), (150, 1), (90, 1), (50, 1), (25, 1),
          (15, 1), (10, 2), (8, 4), (5, 8), (2, 20)]

MAX_RACERS = 3
NO_GUESS = "(no guess)"

# window and variables
root = tk.Tk()
root.title("Sort Race Arena")
root.geometry("1200x720")
root.minsize(900, 600)

algo_vars = {}
for name in ALGORITHMS:
    algo_vars[name] = tk.BooleanVar(value=(name == "Bubble Sort" or name == "Merge Sort"))
data_type = tk.StringVar(value=DATA_TYPES[0])
size = tk.IntVar(value=50)
speed = tk.IntVar(value=5)
guess = tk.StringVar(value=NO_GUESS)


racers = []      # one dictionary per racing algorithm
state = {
    "data": [],          # the starting list of bar heights
    "running": False,
    "after_id": None,
    "scored": False,
    "correct": 0,
    "total": 0,
    "chosen": [],        # the algorithms that are ticked
}


# racers 
def make_racer(name):
    # make a racer dictionary for the given algorithm name, using the current data
    data = state["data"]
    racer = {
        "name": name,
        "arr": data.copy(),                   # the bars on screen
        "original": data.copy(),
        "steps": run_algorithm(name, data),   # every step this algorithm will take
        "position": 0,                        # how many steps have been shown so far
        "comparisons": 0,
        "swaps": 0,
        "done": False,
        "verified": False,
        "last": None,                         # the step that was just shown
    }

    best, avg, worst = COMPLEXITY[name]
    frame = ttk.LabelFrame(panels, text=" " + name + " ")
    info = ttk.Label(frame, text="Best " + best + "  |  Avg " + avg + "  |  Worst " + worst,
                     foreground="#555")
    info.pack(anchor="w", padx=6, pady=(2, 0))
    counter = ttk.Label(frame, font=("Consolas", 10))
    counter.pack(anchor="w", padx=6)
    status_label = ttk.Label(frame, text="Ready", font=("Segoe UI", 10, "bold"))
    status_label.pack(anchor="w", padx=6, pady=(0, 2))
    canvas = tk.Canvas(frame, bg=BG, height=300, highlightthickness=0)
    canvas.pack(fill="both", expand=True, padx=6, pady=(0, 6))
    canvas.bind("<Configure>", on_resize)

    racer["frame"] = frame
    racer["counter"] = counter
    racer["status"] = status_label
    racer["canvas"] = canvas
    return racer


def do_step(racer):
    if racer["done"]:
        return
    if racer["position"] >= len(racer["steps"]):    
        racer["done"] = True
        racer["last"] = None
        racer["verified"] = (racer["arr"] == sorted(racer["original"]))
        return

    step = racer["steps"][racer["position"]]
    racer["position"] += 1
    racer["last"] = step

    kind = step[0]
    i = step[1]
    j = step[2]
    arr = racer["arr"]
    if kind == "compare":
        racer["comparisons"] += 1
    elif kind == "swap":
        arr[i], arr[j] = arr[j], arr[i]
        racer["swaps"] += 1
    elif kind == "write":        # here j is the value being written
        arr[i] = j
        racer["swaps"] += 1


def update_labels(racer):
    text = ("Comparisons: " + str(racer["comparisons"]).ljust(6) +
            " Swaps/Writes: " + str(racer["swaps"]).ljust(6) +
            " Steps: " + str(racer["position"]))
    racer["counter"].config(text=text)
    if racer["done"]:
        if racer["verified"]:
            racer["status"].config(text="✔ Sorted & verified", foreground="#2e7d32")
        else:
            racer["status"].config(text="✘ Not sorted (bug!)", foreground="#c62828")
    elif racer["position"] > 0:
        racer["status"].config(text="Sorting...", foreground="#1565c0")


def draw(racer):
    canvas = racer["canvas"]
    canvas.delete("all")
    w = canvas.winfo_width()
    h = canvas.winfo_height()
    arr = racer["arr"]
    n = len(arr)
    if w < 2 or n == 0:
        return

    bar_w = w / n
    biggest = max(racer["original"])

    # work out which bars are highlighted
    highlight = {}
    if racer["last"] is not None:
        kind = racer["last"][0]
        i = racer["last"][1]
        j = racer["last"][2]
        if kind == "compare":
            highlight[i] = COMPARE
            highlight[j] = COMPARE
        elif kind == "swap":
            highlight[i] = SWAP
            highlight[j] = SWAP
        else:                       # write: only position i changed
            highlight[i] = SWAP

    for index in range(n):
        if racer["done"]:
            colour = DONE
        elif index in highlight:
            colour = highlight[index]
        else:
            colour = BAR
        top = h - (arr[index] / biggest) * (h - 12)
        canvas.create_rectangle(index * bar_w + 0.5, top, (index + 1) * bar_w - 0.5, h,
                                fill=colour, outline="")


def on_resize(event):
    draw_all()


def draw_all():
    for racer in racers:
        draw(racer)


def refresh():
    for racer in racers:
        update_labels(racer)
        draw(racer)


# helpers for the algorithm checkboxes

def selected():
    chosen = []
    for name in ALGORITHMS:
        if algo_vars[name].get():
            chosen.append(name)
    return chosen


def on_algo_toggle():
    chosen = selected()
    if len(chosen) > MAX_RACERS:
        for name in chosen:                      # untick the one that was just added
            if name not in state["chosen"]:
                algo_vars[name].set(False)
        messagebox.showinfo("Too many racers", "Pick at most " + str(MAX_RACERS) + " algorithms.")
        return
    if len(chosen) == 0:                         # at least one racer is needed
        algo_vars[state["chosen"][0]].set(True)
        return
    state["chosen"] = chosen
    build_racers()


def stop_loop():
    state["running"] = False
    if state["after_id"] is not None:
        root.after_cancel(state["after_id"])
        state["after_id"] = None


def build_racers():
    # rebuild the racers for the current data and selected algorithms
    stop_loop()
    for racer in racers:
        racer["frame"].destroy()
    racers.clear()
    for name in selected():
        racers.append(make_racer(name))

    for col in range(len(racers)):
        panels.columnconfigure(col, weight=1, uniform="racers")
        racers[col]["frame"].grid(row=0, column=col, sticky="nsew", padx=4)
    panels.rowconfigure(0, weight=1)
    for col in range(len(racers), MAX_RACERS):
        panels.columnconfigure(col, weight=0, uniform="")

    names = []
    for racer in racers:
        names.append(racer["name"])
    if len(names) > 1:
        guess_box.config(values=[NO_GUESS] + names)
    else:
        guess_box.config(values=[NO_GUESS])
    guess.set(NO_GUESS)
    state["scored"] = False
    start_btn.config(text="▶ Start")
    pause_btn.config(text="⏸ Pause")
    set_status("Choose your racers and a starting pattern, make a prediction, "
               "then press Start. Use Step to go one move at a time.")
    for racer in racers:
        update_labels(racer)


def set_status(text):
    status.config(text=text)


# functions for the controls

def new_data():
    state["data"] = make_data(data_type.get(), size.get())
    build_racers()


def on_pattern_change(event):
    new_data()


def set_size(value):
    size.set(int(float(value)))


def on_size_release(event):
    new_data()


def set_speed(value):
    speed.set(round(float(value)))


def reset():
    build_racers()          # same data but with new racers


def all_done():
    for racer in racers:
        if not racer["done"]:
            return False
    return True


def any_started():
    for racer in racers:
        if racer["position"] > 0:
            return True
    return False


def start():
    if state["running"]:
        return
    if all_done():           # restart after a finished race
        build_racers()
    state["running"] = True
    pause_btn.config(text="⏸ Pause")
    set_status("🏁 Racing...")
    tick()


def pause():
    if state["running"]:
        stop_loop()
        pause_btn.config(text="▶ Resume")
        set_status("Paused. Press Resume, or Step to advance one operation.")
    elif not all_done() and any_started():
        start()              # resume after a pause


def single_step():
    if state["running"] or all_done():
        return
    advance_all()
    refresh()
    pause_btn.config(text="▶ Resume")
    if all_done():
        finish_race()


def advance_all():
    for racer in racers:
        do_step(racer)


def tick():
    # show the next batch of steps for all racers, then schedule the next tick
    state["after_id"] = None
    if not state["running"]:
        return
    delay, batch = SPEEDS[speed.get() - 1]
    for k in range(batch):
        advance_all()
    refresh()
    if all_done():
        finish_race()
    else:
        state["after_id"] = root.after(delay, tick)


def get_steps(racer):
    # used for sorting the racers: fewer steps = finished earlier
    return racer["position"]


def finish_race():
    stop_loop()
    start_btn.config(text="▶ Race again")
    ranking = sorted(racers, key=get_steps)
    best = ranking[0]["position"]
    winners = []
    for racer in ranking:
        if racer["position"] == best:
            winners.append(racer["name"])

    lines = []
    place = 1
    for racer in ranking:
        lines.append(str(place) + ". " + racer["name"] + " - " + str(racer["position"]) +
                     " steps (" + str(racer["comparisons"]) + " comparisons, " +
                     str(racer["swaps"]) + " swaps/writes)")
        place += 1
    msg = "🏆 Winner: " + " & ".join(winners) + "\n" + "   ".join(lines)

    your_guess = guess.get()
    if your_guess != NO_GUESS and not state["scored"]:
        state["scored"] = True
        state["total"] += 1
        if your_guess in winners:
            state["correct"] += 1
            msg += "\n✅ Your prediction (" + your_guess + ") was right!"
        else:
            msg += "\n❌ You predicted " + your_guess + ". The winner was " + " & ".join(winners) + "."
        score_label.config(text="Score: " + str(state["correct"]) + " / " + str(state["total"]))
    set_status(msg)


# build the window

# top row: all the controls
top = ttk.Frame(root)
top.pack(fill="x", padx=8, pady=(8, 4))

# which algorithms race
box = ttk.LabelFrame(top, text=" Racers (pick 1-" + str(MAX_RACERS) + ") ")
box.pack(side="left", padx=(0, 8), fill="y")
for name in ALGORITHMS:
    ttk.Checkbutton(box, text=name, variable=algo_vars[name],
                    command=on_algo_toggle).pack(anchor="w", padx=6)

# data options
opts = ttk.LabelFrame(top, text=" Data ")
opts.pack(side="left", padx=(0, 8), fill="y")
ttk.Label(opts, text="Starting pattern:").grid(row=0, column=0, sticky="w", padx=6)
combo = ttk.Combobox(opts, textvariable=data_type, values=DATA_TYPES, state="readonly", width=18)
combo.grid(row=0, column=1, padx=6, pady=2)
combo.bind("<<ComboboxSelected>>", on_pattern_change)
ttk.Label(opts, text="Array size:").grid(row=1, column=0, sticky="w", padx=6)
size_scale = ttk.Scale(opts, from_=10, to=120, variable=size, length=150, command=set_size)
size_scale.grid(row=1, column=1, padx=6)
size_scale.bind("<ButtonRelease-1>", on_size_release)
ttk.Label(opts, textvariable=size).grid(row=1, column=2)
ttk.Label(opts, text="Speed:").grid(row=2, column=0, sticky="w", padx=6)
speed_scale = ttk.Scale(opts, from_=1, to=10, variable=speed, length=150, command=set_speed)
speed_scale.grid(row=2, column=1, padx=6)
ttk.Label(opts, textvariable=speed).grid(row=2, column=2)

# buttons
btns = ttk.LabelFrame(top, text=" Controls ")
btns.pack(side="left", padx=(0, 8), fill="y")
start_btn = ttk.Button(btns, text="▶ Start", width=12, command=start)
start_btn.grid(row=0, column=0, padx=4, pady=2)
pause_btn = ttk.Button(btns, text="⏸ Pause", width=12, command=pause)
pause_btn.grid(row=0, column=1, padx=4, pady=2)
ttk.Button(btns, text="⏭ Step", width=12, command=single_step).grid(row=1, column=0, padx=4, pady=2)
ttk.Button(btns, text="↺ Reset", width=12, command=reset).grid(row=1, column=1, padx=4, pady=2)
ttk.Button(btns, text="🎲 New data", width=26, command=new_data).grid(
    row=2, column=0, columnspan=2, padx=4, pady=2)

# prediction game
game = ttk.LabelFrame(top, text=" Predict the winner ")
game.pack(side="left", fill="y")
ttk.Label(game, text="Who finishes first?").pack(anchor="w", padx=6)
guess_box = ttk.Combobox(game, textvariable=guess, state="readonly", width=18)
guess_box.pack(padx=6, pady=2)
score_label = ttk.Label(game, text="Score: 0 / 0", font=("Segoe UI", 11, "bold"))
score_label.pack(padx=6, pady=2)

# colour legend
legend = ttk.Frame(root)
legend.pack(fill="x", padx=10)
legend_items = [(BAR, "waiting"), (COMPARE, "comparing"),
                (SWAP, "swapping / writing"), (DONE, "sorted")]
for colour, text in legend_items:
    tk.Label(legend, bg=colour, width=2).pack(side="left", padx=(0, 3))
    ttk.Label(legend, text=text).pack(side="left", padx=(0, 14))

# the area that holds the racer panels
panels = ttk.Frame(root)
panels.pack(fill="both", expand=True, padx=8)

# message at the bottom
status = ttk.Label(root, text="", font=("Segoe UI", 11), wraplength=1100, justify="left")
status.pack(fill="x", padx=10, pady=8)

# start the program
state["chosen"] = selected()
new_data()
root.mainloop()