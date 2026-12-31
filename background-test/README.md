# Background computer use on macOS while someone types

TandemClick 1.1.45 completed 300 tasks while a script typed 21,191 characters into another window. Every character arrived in order. The pointer stayed still and the same window kept keyboard focus.

## December 21, 2026. One hundred trials per task

| Task | Completed | Passed all input checks | Foreground characters |
| --- | ---: | ---: | ---: |
| Two agents typing | 100/100 | 100/100 | 5,951 |
| Copy and paste | 100/100 | 98/100 | 9,449 |
| Draw in Paint | 100/100 | 100/100 | 5,791 |

We ran the three tasks in order for 100 rounds on macOS 26.6.2 in a virtual machine. Passing meant the task finished correctly without a tool error or any of the input changes defined below.

- Both agents filled the correct fields. The two MCP typing calls overlapped in 86 runs. The field logs did not show enough intermediate edits to measure keystroke overlap.
- All pastes put the right text in the destination. The system clipboard changed twice before the copy command, once before any tool call in that trial. Both changes counted against the result. Clipboard sharing was on for the first 29 trials. We disabled it during trial 30. All 270 subsequent trials passed. The cause of the two changes is unknown.
- The stroke appeared in Safari in every trial. Window order across displays changed in all 100 drawing trials. We counted that separately from a change of active app or keyboard focus.

[Download the task totals](runs-100.csv) or [read the measurement method](https://tandemclick.com/background-test/#input-checks). The file contains one summary per task. The sharing columns count trials before, during and after the change. The overlap column only applies to the two-agent task. The Python script sums these totals separately from the earlier comparison.

## December 31, 2026. Freefall 0.6.0

Freefall 0.6.0 repeated the five tasks of December 26 with the same method, on the same virtual Mac with macOS 26.6.2. TandemClick was not run again.

| Task | Freefall 0.6.0 | Freefall 0.3.1 (December 26) |
| --- | ---: | ---: |
| Click a button | 3/3 | 3/3 |
| Fill in a text field | 3/3 (field focused first) | 3/3 |
| Copy one field and paste it into another | 0/3 | 0/3 |
| Move a slider | 0/3 (drag) | 0/3 (drag) |
| Draw a line in a paint app in Safari | 0/3 | 0/3 |

- Typing straight into the field while a button had the focus made Freefall ask for approval. Nobody answered, so it sent nothing in three further runs, listed as `type_without_focus`.
- In the nine unfinished runs Freefall reported the steps it sent as ok while the target did not change. In the drawing task it sent six of seven strokes, its limit for one turn.
- For copy and paste the script clicked into each field before the shortcuts, as the 0.6.0 prompt asks. On December 26 it focused the fields.
- In all 18 runs the pointer stayed still, the active app and the window with keyboard focus stayed the same, no typed character was lost and the system clipboard did not change.
- Arrow keys on the slider, Drive mode, visible windows and a real model were not tested.

[Download all 48 runs](runs-freefall.csv) or [read the full comparison](https://tandemclick.com/guides/freefall-vs-tandemclick/#test).

## December 26, 2026. Freefall and TandemClick on five tasks

Freefall 0.3.1 and TandemClick 1.1.45 each tried five tasks three times in a fully covered window on macOS 26.6.2 in a virtual machine, while a script typed in front. Freefall ran in Background mode with Private mode for the target app.

| Task | Freefall 0.3.1 | TandemClick 1.1.45 |
| --- | ---: | ---: |
| Click a button | 3/3 | 3/3 |
| Fill in a text field | 3/3 | 3/3 |
| Copy one field and paste it into another | 0/3 | 3/3 |
| Move a slider | 0/3 (drag) | 3/3 (value set) |
| Draw a line in a paint app in Safari | 0/3 | 3/3 |

- A script stood in for the model. Freefall sent it the usual prompt with its element list and carried out the reply, for example `press #7`. TandemClick got the same tasks as MCP calls. The slider steps differ because TandemClick can set a value directly.
- In the nine unfinished runs Freefall reported every step as ok while the target did not change.
- In all 30 runs the pointer stayed still, the active app and the window with keyboard focus stayed the same and no typed character was lost.
- The system clipboard changed in five runs, three with Freefall and two with TandemClick, all on tasks that do not use it. The virtual machine shared its clipboard with the host, so we draw no conclusion from that column.
- We did not test Freefall's Drive mode, visible windows or a real model. Three runs per task are too few to rank the tools for other apps.

[Download the runs](runs-freefall.csv) or [read the full comparison](https://tandemclick.com/guides/freefall-vs-tandemclick/#test).

## December 10 and 11, 2026. Four tools on 13 tasks

The data below covers the December 10 and 11 test of TandemClick 1.1.40. In a [separate menu retest with 1.1.41](https://tandemclick.com/background-test/#menu-retest), every typed character arrived in all four runs. With a typing pause, the selection succeeded three times. With continuous typing, the tool asked the agent to retry.

[Download the 208 observations](runs.csv) or run `python3 background-test/summarize.py` from the repository root. The script recomputes these totals offline with Python 3 and the standard library. It does not install or run the drivers.

| Driver | Finished | Finished without interference | Characters lost across all attempts |
| --- | ---: | ---: | ---: |
| Cua Driver 0.73.7 | 28/39 | 27/39 | 3 |
| TandemClick 1.1.40 | 27/39 | 24/39 | 4 |
| agent-desktop 1.4.1 | 21/39 | 21/39 | 0 |
| Peekaboo 4.9.11 | 22/39 | 15/39 | 176 |
| agent-desktop 1.4.1, headed | 25/39 | 0/39 | 1,159 |

The totals include refusals. The [task comparison](https://tandemclick.com/background-test/#results-by-task) marks tasks a tool declined in all three attempts.

## How to read the original comparison

TandemClick ran the test on December 10 and 11, 2026 in a macOS 26.6.2 virtual machine. A script typed six characters per second in the front window. Behind it each driver attempted 13 tasks three times. We also ran each task once with no driver input. These 13 controls had no interference. Their finished field is false because no agent was asked to finish anything.

- **finished** records whether the target reached the intended state. A refusal can be the right response. See **tool_status** to distinguish a refusal from an error.
- **Finished without interference** requires success, no pointer travel, no change of front app or key window, an unchanged clipboard and zero missing or unexpected characters. The pointer was sampled at 100 Hz.
- **chars_lost** counts missing characters while the driver ran. Durations and the amount typed varied. Absolute losses are not comparable error rates.
- **agents_changed_apps_at_the_same_time** applies only to the two-agent task. The original calculation included the initial empty fields. Disregard this column. Rechecking the actual edits confirmed overlap in all three TandemClick 1.1.40 runs. In the default modes of Cua Driver and agent-desktop, at least one field changed in a single step each time, so overlap could not be established.

This measures scripted input on one Mac. The sample is too small to rank tools for other apps. No language model selected actions. This comparison does not cover Windows, Skydive, Freefall or Opensky.

[Results by task and measurement method](https://tandemclick.com/background-test/) · [Separate retest after the menu fix in 1.1.41](https://tandemclick.com/background-test/#menu-retest) · [Windows recording](https://tandemclick.com/guides/claude-computer-use-windows/#the-recording-an-agent-fills-in-a-form-behind-your-note)
