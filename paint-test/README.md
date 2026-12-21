# The Paint Test

On 10 December 2026 three models drew a pelican riding a bicycle at the same time in separate JS Paint windows on one macOS virtual machine. TandemClick supplied the mouse actions. Each model planned the drawing and had one rehearsal. These files are the action sequences for the recorded drawings, with no machine or account identifiers.

[Watch the recording and compare the pictures](https://tandemclick.com/paint-test/). To verify the table, run `python3 paint-test/summarize.py` from the repository root. It reads JSON locally and never sends input to a window.

| Model | Clicks | Drags | Intermediate points |
| --- | ---: | ---: | ---: |
| [Claude Opus 5.5](claude-opus-5-5.json) | 24 | 21 | 374 |
| [GPT-6.2 Astra](gpt-6-2-astra.json) | 18 | 27 | 308 |
| [Gemini 4 Neon](gemini-4-neon.json) | 20 | 25 | 99 |

A click selects a tool, color or fill location. A drag traces one stroke between the start and end coordinates, passing through the intermediate points in `args.path`. Coordinates are relative to each 474 by 678 pixel window. The number of points describes how a model planned its strokes. It does not measure image quality or reasoning speed. One example per model cannot establish a ranking.

For controlled trials with someone typing in front of the drawing window, see the [background input experiment](../background-test/).
