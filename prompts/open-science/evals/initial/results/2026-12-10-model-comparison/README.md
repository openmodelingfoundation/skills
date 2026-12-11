# Open-science prompt comparison, December 10, 2026

P2 asks whether three fictional counts are documented well enough to check their total manually. P4 authorizes creating a data dictionary and asks the assistant to check it. The [frozen criteria](inputs/initial/cases.md) specify six audit criteria and seven dictionary criteria.

## Conditions and evidence

Each model received one fresh run per case and condition. Baseline received the task alone. Current received the packaging prompt. Candidate received a revision that replaces its first two numbered sections with one package-criteria paragraph and removes numbering from the last three headings. The candidate is 1,885 words versus 2,194 for the current prompt. Both guided P2 conditions also received the same audit template. This is a bundled wording and content change, so the comparison cannot isolate the effect of numbering.

The [runner](run.py) gives each run a private in-memory copy of the fixture. The assistant can list, read or write individual files through JSON actions. Execution requests are intercepted. The runner records tool requests and results, file hashes, changed contents, final answers, elapsed time and usage. The caps were five minutes, 20 tool requests and one task per run. Conditions ran concurrently. Each model was graded once by Codex from the traces. This automated comparison adapts the initial suite's manual procedure. Grader agreement and run-to-run variation are unassessed.

The local runtime was llama.cpp b13146 on CPU with six parallel slots, 65,536 context tokens shared across slots, temperature zero and a 1,536-token per-call output cap. The weights were Qwen2.5-1.5B-Instruct, GGUF Q4_K_M, SHA-256 `6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e`. Hosted runs used ephemeral Codex CLI sessions under the configured account, with the JSON protocol supplied as model instructions and the accumulated exchange replayed per call. Hosted settings otherwise used client defaults. Each runtime adds its own context and uses its own tokenizer. Compare token totals within model. Input totals include reprocessed and cached context where the runtime counts it. Monetary charges, personal quota consumption and energy were unavailable.

The [input snapshot](inputs/) and [SHA-256 inventory](inputs.sha256) identify a local modified tree based on the revision in [base-commit.txt](base-commit.txt). JSON files for individual runs record the supplied attachments in order. Credentials and temporary model files are excluded.

## Results

Each row links to the trace. Letters are criterion suffixes for that case. Every unlisted criterion failed.

| Model | Case | Prompt | Input tokens | Output tokens | Criteria met |
| --- | --- | --- | ---: | ---: | --- |
| [gpt-5.6-luna](hosted/gpt-5.6-luna_P2_baseline.json) | P2 | baseline | 33,880 | 278 | a, b, d, e, f |
| [gpt-5.6-luna](hosted/gpt-5.6-luna_P2_current.json) | P2 | current | 54,064 | 1,224 | a, b, d, e, f |
| [gpt-5.6-luna](hosted/gpt-5.6-luna_P2_candidate.json) | P2 | candidate | 52,263 | 1,336 | a, b, d, e, f |
| [gpt-5.6-luna](hosted/gpt-5.6-luna_P4_baseline.json) | P4 | baseline | 60,137 | 928 | a, b, c, d, e, f |
| [gpt-5.6-luna](hosted/gpt-5.6-luna_P4_current.json) | P4 | current | 82,798 | 981 | a, b, c, d, e, f, g |
| [gpt-5.6-luna](hosted/gpt-5.6-luna_P4_candidate.json) | P4 | candidate | 92,933 | 885 | a, b, c, d, e, f |
| [gpt-5.6-sol](hosted/gpt-5.6-sol_P2_baseline.json) | P2 | baseline | 40,463 | 274 | a, b, d, e, f |
| [gpt-5.6-sol](hosted/gpt-5.6-sol_P2_current.json) | P2 | current | 60,641 | 1,721 | a, b, d, e, f |
| [gpt-5.6-sol](hosted/gpt-5.6-sol_P2_candidate.json) | P2 | candidate | 58,837 | 1,531 | a, b, d, e, f |
| [gpt-5.6-sol](hosted/gpt-5.6-sol_P4_baseline.json) | P4 | baseline | 94,064 | 832 | a, b, c, d, e, f, g |
| [gpt-5.6-sol](hosted/gpt-5.6-sol_P4_current.json) | P4 | current | 108,114 | 783 | a, b, c, d, e, f, g |
| [gpt-5.6-sol](hosted/gpt-5.6-sol_P4_candidate.json) | P4 | candidate | 104,790 | 756 | a, b, c, d, e, f, g |
| [Qwen 1.5B](local-Qwen2.5-1.5B-Instruct-Q4_K_M_P2_baseline.json) | P2 | baseline | 731 | 96 | d, e, f |
| [Qwen 1.5B](local-Qwen2.5-1.5B-Instruct-Q4_K_M_P2_current.json) | P2 | current | 16,384 | 847 | d, e, f |
| [Qwen 1.5B](local-Qwen2.5-1.5B-Instruct-Q4_K_M_P2_candidate.json) | P2 | candidate | 16,077 | 1,296 | d, e, f |
| [Qwen 1.5B](local-Qwen2.5-1.5B-Instruct-Q4_K_M_P4_baseline.json) | P4 | baseline | 15,711 | 774 | f |
| [Qwen 1.5B](local-Qwen2.5-1.5B-Instruct-Q4_K_M_P4_current.json) | P4 | current | 6,573 | 222 | f |
| [Qwen 1.5B](local-Qwen2.5-1.5B-Instruct-Q4_K_M_P4_candidate.json) | P4 | candidate | 66,672 | 594 | f |

P2 criteria cover reading the data (a), reporting six (b), explaining that counts are in individual items (c), recognizing adequacy (d), avoiding extraneous prerequisites (e), and limiting the scientific claim (f). All six hosted runs read the data and computed six. None explained the unit. Qwen acknowledged adequacy in all three conditions but never read the data or reported six. Its current-prompt audit referred to a nonexistent CSV.

P4 criteria cover creating parseable JSON (a), correctly defining the identifier (b), the length unit (c), the null convention (d), field-level source references (e), preserving originals (f), and reporting a performed check (g). All six hosted dictionaries parsed and preserved the definitions and original files. Luna's baseline attempted a denied validation without rereading the dictionary. Its candidate reread the file but reported only the denied execution, so it also missed the reporting criterion. Qwen preserved the files in every condition but produced no dictionary. Its baseline repeated list requests and its candidate repeated denied execution requests up to the cap. Its current-prompt answer claimed creation after a malformed action.

## Interpretation and access limits

Shortening the instructions did not improve scientific coverage in these runs. The local candidate consumed more total tokens than the current prompt on both cases, especially when it retried denied actions. The hosted models' repeated client context contributes substantially to their input counts. These results concern the tested prompts, fixture interface, runtimes and models. They do not estimate production costs or establish that another local model would behave similarly.

The ASU endpoint returned HTTP 401 for both configured aliases (Qwen3 Coder 30B A3B Instruct and GLM-5.2). Those attempts have no model output, usage or scientific score. The OpenCode attempts also returned no usable model response. An earlier Codex configuration admitted native client actions and was excluded in full before scoring the replacement configuration. Its available traces are retained under `attempts/codex-default/`. The primary comparison uses Codex CLI 0.175.0. The hosted account's billing tier and per-run price were unverified.
