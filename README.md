# Does a coding agent understand Finglish?

Tasks, code and every answer behind the article [I Write to My Coding Agent in Finglish. Does It Understand Me?](https://medium.com/@miladshabanii/i-write-to-my-coding-agent-in-finglish-does-it-understand-me-65a2675f4904) on Medium.

Finglish is Persian typed with Latin letters. 20 small programming tasks exist in English (`en`), Persian script (`fa`) and Finglish (`fi`). The Persian and the Finglish text use the same words. A coding agent gets one text, writes a function, and hidden checks test every rule. A run counts as right only if all checks pass.

## Results

| Model | English | Persian script | Finglish |
| :-- | --: | --: | --: |
| Claude Sonnet 5.5 | 50/50 | 50/50 | 50/50 |
| GPT-6.2 Sol | 57/60 | 60/60 | 60/60 |
| GLM-5.3 Flash | 60/60 | 60/60 | 58/60 |
| GPT-6 Luna | 55/60 | 59/60 | 57/60 |
| Claude Sonnet 5.6 | 60/60 | 60/60 | 57/60 |
| GPT-5.6 Luna | 56/60 | 58/60 | 55/60 |
| DeepSeek V4.1 Flash | 59/60 | 59/60 | 55/60 |
| Qwen4 35B | 58/60 | 58/60 | 53/60 |
| Claude Haiku 5.5 | 100/100 | 100/100 | 86/100 |
| Gemma 4 31B | 60/60 | 60/60 | 51/60 |
| Claude Sonnet 4.6 | 55/60 | 57/60 | 50/60 |
| gpt-oss-120b | 57/60 | 55/60 | 46/60 |
| Claude Haiku 4.5 | 52/60 | 56/60 | 30/60 |
| Mistral Small 4 | 24/40 | 11/40 | 2/40 |

- Without Mistral, 810 runs per language: 31 wrong in English, 18 in Persian script, 102 in Finglish.
- Finglish minus Persian script: 10 points more wrong runs (95% interval over tasks: 6 to 15).
- In `split_bill`, the Finglish word *dirtar* ("later") was turned into "earlier" in 19 of 41 runs, by 8 of 13 models. It never happened in English or in Persian script.
- Two repairs with Claude Haiku 5.5 on the first ten tasks: textbook spelling 39/50, "first translate to English" 37/50, no repair 37/50.

## Read this before you use the numbers
- 20 small tasks and one person's spelling. The texts were written for this test.
- Claude models ran in Claude Code, all others in OpenCode through OpenRouter. Compare languages inside one row, not rows with each other.
- Three checks are not counted, in any language, because more than one answer is fair (`NOT_COUNTED` in `score.py`).
- The `stock` text was unclear and was fixed in all languages. The English texts of `quiz_score` and `split_bill` did not say exactly the same as the Persian ones and were fixed. All affected runs were done again; the old ones are in `results/before_fix_*.jsonl`.
- The number of repeats was raised from two to three for eight models after a first look at the results. Mistral stayed at two.
- A run that left no usable file counts as wrong. For Mistral this is 26 of 120 runs.

## Files
| Path | Content |
| :-- | :-- |
| `tasks.py`, `tasks2.py` | the 20 tasks: three texts, inputs, reference answer |
| `textbook.py` | the first ten tasks in textbook Finglish |
| `run_claude_code.py`, `run_opencode.py` | run one agent on the tasks |
| `translate_sentence.py` | ask for a translation of single sentences only |
| `score.py` | prints all numbers above |
| `results/` | every run: code, reply, checks (local paths replaced) |

## Reproduce
The tables need no model calls and no packages: `python3 score.py`

New runs need the agents installed. They execute code written by a model, so use a machine or container where that is fine.
```bash
python3 run_claude_code.py claude-haiku-5-5 1 en,fa,fi 1
OPENROUTER_API_KEY=... OC_CACHE=/tmp/oc python3 run_opencode.py 1 2 5 openai/gpt-6-luna
```

## Licence
Code: MIT. Texts and results: CC BY 4.0.

Milad Shabani, [ORCID 0009-0002-0721-5103](https://orcid.org/0009-0002-0721-5103)
