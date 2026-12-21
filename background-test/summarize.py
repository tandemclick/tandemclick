"""Recompute the background input comparison using Python 3, with no network or drivers."""
import csv
from collections import defaultdict
from pathlib import Path


def undisturbed(row):
    return (
        row["clipboard_changed"] == "False"
        and all(int(row[key]) == 0 for key in (
            "pointer_moved_px", "front_app_changes", "key_window_changes",
            "chars_lost", "chars_foreign",
        ))
    )


groups = defaultdict(list)
with Path(__file__).with_name("runs.csv").open(newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        groups[row["tool"], row["version"], row["mode"]].append(row)

print("Tool / version / mode | Attempts | Finished | Finished without interference | Characters lost")
for group, runs in sorted(groups.items()):
    if group[0] == "No tool (baseline)":
        print(f"Controls without interference: {sum(map(undisturbed, runs))}/{len(runs)}")
        continue
    done = sum(row["finished"] == "True" for row in runs)
    passed = sum(row["finished"] == "True" and undisturbed(row) for row in runs)
    lost = sum(int(row["chars_lost"]) for row in runs)
    print(" ".join(filter(None, group)), len(runs), done, passed, lost, sep=" | ")

default = [row for (name, _, mode), group in groups.items()
           if name != "No tool (baseline)" and mode == "default" for row in group]
parallel = [row for row in default if row["tool"] == "TandemClick" and row["task"] == "two_agents"]
if all(row["finished"] == "True"
       and undisturbed(row) for row in parallel) and parallel:
    characters = sum(int(row["user_chars_typed"]) for row in parallel)
    print(f"TandemClick: {characters} characters preserved across {len(parallel)} parallel typing trials.")

print("Default modes | Clean completions / attempts (declined tasks marked separately)")
for task in sorted({row["task"] for row in default}):
    print(task)
    for tool in sorted({row["tool"] for row in default}):
        rows = [row for row in default if row["task"] == task and row["tool"] == tool]
        passed = sum(row["finished"] == "True" and undisturbed(row) for row in rows)
        declined = sum(row["tool_status"] == "refused" for row in rows)
        print(f"  {tool}: {passed}/{len(rows)} ({declined} declined)")

# The December 21 follow-up publishes task totals, separately from the original observations.
with Path(__file__).with_name("runs-100.csv").open(newline="", encoding="utf-8") as file:
    totals = list(csv.DictReader(file))
if sorted(row["task"] for row in totals) != ["canvas", "copy_paste", "two_agents"]:
    raise ValueError("Expected one summary per follow-up task")
fields = ("attempts", "completed", "passed_input_checks", "foreground_characters", "clipboard_changed_runs")
print("TandemClick 1.1.45 | Attempts | Completed | Passed input checks | Foreground characters | Clipboard changes by run")
for row in totals:
    if int(row["attempts"]) != 100:
        raise ValueError("Expected 100 attempts per task")
    print(row["task"], *(row[key] for key in fields), sep=" | ")
print("Total", *(sum(int(row[key]) for row in totals) for key in fields), sep=" | ")
