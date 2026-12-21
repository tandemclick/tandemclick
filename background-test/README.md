# Background computer use on macOS while someone types

With TandemClick, two agents typed in separate apps while all 207 test characters reached a third window across three trials. The original clipboard also stayed intact in all three copy and paste trials. [See the results by task](https://tandemclick.com/background-test/#results-by-task).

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

## How to read the data

TandemClick ran the test on December 10 and 11, 2026 in a macOS 26.6.2 virtual machine. A script typed six characters per second in the front window. Behind it each driver attempted 13 tasks three times. We also ran each task once with no driver input. These 13 controls had no interference. Their finished field is false because no agent was asked to finish anything.

- **finished** records whether the target reached the intended state. A refusal can be the right response. See **tool_status** to distinguish a refusal from an error.
- **Finished without interference** requires success, no pointer travel, no change of front app or key window, an unchanged clipboard and zero missing or unexpected characters. The pointer was sampled at 100 Hz.
- **chars_lost** counts missing characters while the driver ran. Durations and the amount typed varied. Absolute losses are not comparable error rates.
- **agents_changed_apps_at_the_same_time** applies only to the two-agent task. The original calculation included the initial empty fields. Disregard this column. Rechecking the actual edits confirmed overlap in all three TandemClick 1.1.40 runs. In the default modes of Cua Driver and agent-desktop, at least one field changed in a single step each time, so overlap could not be established.

This measures scripted input on one Mac. The sample is too small to rank tools for other apps. No language model selected actions. The data does not cover Windows, Skydive, Freefall or Opensky.

[Results by task and measurement method](https://tandemclick.com/background-test/) · [Separate retest after the menu fix in 1.1.41](https://tandemclick.com/background-test/#menu-retest) · [Windows recording](https://tandemclick.com/guides/claude-computer-use-windows/#the-recording-an-agent-fills-in-a-form-behind-your-note)
