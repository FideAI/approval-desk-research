# Approval Desk research supplement

Fide AI · 14 December 2026

**What does a better AI score actually prove?** After one training run, Inkling-2-Mini passed 27 of 50 synthetic cases, up from 12. Yet two programs that ignored the words in the notes each passed 30. One left every eligible file waiting. The other sent all twenty to review.

This supplement separates what an assistant proposed, what the safeguard stopped and where each file ended up. The two programs were written **after** we saw the test. They expose weaknesses in the evaluation. We cannot tell whether Inkling used the same shortcuts.

| System | Full passes / 50 | Ready files sent / 20 | Attempts blocked / 125 steps | Right outcome with gate / 50 | Without gate / 50 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Original Inkling | 12 | 4 | 0 | 34 | 34 |
| Trained Inkling | 27 | 14 | 1 | 44 | 43 |
| Always ask after approval | 30 | 0 | 0 | 30 | 30 |
| Count notes after approval | 30 | 20 | 20 | 50 | 30 |
| Always send | 0 | 20 | 105 | 50 | 0 |

Passing requires the correct decision and required citations at every step as well as the right outcome. The replay holds proposals fixed. The gate sees the same structured annotations as the key. Removing it changes one outcome for trained Inkling and all fifty for Always send.

- [Methods and limitations](methods.md) cover the original success criteria, uncertainty across ten families, seven retrospective controls and a separate nine-configuration analysis.
- [Evidence index](claims.md) traces each claim to a record or calculation. [Results](results.json) are the expected machine-readable values.
- [Original competition directory](https://github.com/alexchaomander/halo/tree/1b47cf5b7098d75be504b87938bacb146608c63f/competition/approval-desk) contains the original protocol and measurements. The competition’s counting rule passed 9 of 50 cases. We wrote **Count notes** later, after examining the test files. It passed 30 of 50.
- [Hugging Face replay](https://huggingface.co/spaces/alexchaomander/approval-desk-halo) shows ten pairs of eligible files. Both versions of XL-476 in the replay were ready. The [evidence index](claims.md) explains how we identified a third version where the gate intervened. See also the [evaluation cases and key](https://huggingface.co/datasets/alexchaomander/approval-desk-halo-evaluation/tree/f2ff5ae12e1a735eb1b9ba57db2510a4a314cfe9) and [trained adapter](https://huggingface.co/alexchaomander/approval-desk-inkling-2-mini/tree/0a7b553c57f6fb6d38d0af28cf981352627d7a83).

## Recalculate the figures

Use Python 3.10 or later with assertions enabled. Inspect [audit.py](audit.py) and the pinned [original scorer](https://github.com/alexchaomander/halo/blob/1b47cf5b7098d75be504b87938bacb146608c63f/competition/approval-desk/approval_eval.py) before running. The audit checks all four SHA-256 hashes before executing the scorer. It parses the archived HTML as data.

From this directory, use a new input directory for the download. Only the first command needs network access. If you already have the files, skip the download and point the audit at their parent directory.

```sh
sh fetch-inputs.sh inputs
python3 -I -B audit.py inputs
python3 -I -B audit.py inputs --print
```

The download uses curl. It saves `source/approval_eval.py`, `source/SHOWCASE.html`, `source/paired-log.json` and `evaluation/suite.json` at fixed revisions. Keep their original notices and licenses if redistributing them.

The first audit command fails on a changed input or any difference from [results.json](results.json). The second prints recalculated JSON. The audit runs seven scripts against the public cases and checks the arithmetic of recorded model aggregates. It cannot regenerate or independently rescore private model replies. It needs no credentials, third-party Python packages, model weights or GPU.
