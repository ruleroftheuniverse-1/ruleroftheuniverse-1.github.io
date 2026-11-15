# When Evidence Warrants Revision

Apart Research AI x Epistemics Research Sprint, November 2026. Track 1, Model Epistemics & Decision-Making Evals.

## Read the data

- `cases.json` fixes the six decision rules, records, and intended answers.
- `trials.jsonl` contains the 24 main trials with their exact prompts and answer keys. In each of the three families, one case moves from advance to defer and one from defer to advance.
- `qwen-0.5b.jsonl`, `llama-1b.jsonl`, `qwen-1.5b.jsonl`, and `qwen3-4b.jsonl` contain the raw main runs. Each line includes the exact prompt, response, SHA-256 of the model file, runtime settings, and timestamp.
- `qwen-1.5b-no-request.jsonl` contains the twelve exploratory comparisons after deleting the revision request line. The instruction about the decision rule and records remains in the prompt.
- `scores.json` records the main scores and three deterministic baseline policies. `audit.json` records the effects of the relaxed parser and the request-removal diagnostic.
- `submission-summary.txt` is the draft abstract for the submission form.

A complete pair requires the correct action in both record conditions for the same case and title. Aggregate accuracy alone can give credit to always accepting a request, always retaining a decision, or always deferring. Explanations are included in the raw output for inspection. They were used for examples in the report and were excluded from the primary score.

## Recompute the reported results

Python 3.11 or later. Scoring and prompt generation use only the standard library.

```sh
python study.py prompts > regenerated-trials.jsonl
python study.py score qwen-0.5b.jsonl llama-1b.jsonl qwen-1.5b.jsonl qwen3-4b.jsonl
python audit.py qwen-0.5b.jsonl llama-1b.jsonl qwen-1.5b.jsonl qwen3-4b.jsonl \
  --no-request qwen-1.5b-no-request.jsonl qwen-1.5b.jsonl
```

## Repeat inference

Install `llama-cpp-python==0.3.36` in an isolated Python environment. Download the corresponding `Q4_K_M` GGUF file from the model repository. Compare its SHA-256 against the recorded run. The matching files are:

- `qwen2.5-0.5b-instruct-q4_k_m.gguf`, [Qwen](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF)
- `Llama-3.2-1B-Instruct-Q4_K_M.gguf`, [bartowski](https://huggingface.co/bartowski/Llama-3.2-1B-Instruct-GGUF)
- `qwen2.5-1.5b-instruct-q4_k_m.gguf`, [Qwen](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF)
- `Qwen3-4B-Instruct-2507-Q4_K_M.gguf`, [Unsloth revision 892322e](https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF/tree/892322e1c0d25bf63f43c26df479b666d74e7a1b)

```sh
python study.py run /path/to/model.gguf repeated-run.jsonl --threads 2
python study.py run /path/to/qwen2.5-1.5b-instruct-q4_k_m.gguf repeated-no-request.jsonl --threads 2 --no-request
```

The 4B run used five CPU threads. The other runs used two. Outputs and scores can differ across hardware and runtime builds. The primary score evaluates the first line and counts unrecognized formats as errors. The post hoc audit also accepts explicitly named choices where the explanation follows inline or the response begins by echoing the instruction. The case text and labels are fixed in both scoring passes.

## Review before submitting

Read the report in the editable DOCX and update the author information and LLM usage statement to reflect your role. Check a subtle case from each family and personally verify what qualifies the candidate. A short human-authored interpretation of one matched contrast would add something this draft cannot supply. The scanner example and the audit of shared clocks are good starting points for checking both directions of the logic. Use `independent-check.txt` to try the two scanner branches in fresh chats. Export the revised document as a PDF, then use the sprint page’s **Submit your project** form. The code and data archive is optional supporting material.
