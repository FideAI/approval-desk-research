"""Recalculate Approval Desk figures from public files. No models, network or third-party packages."""
import argparse
import copy
import hashlib
import itertools
import json
import math
from pathlib import Path
import random
import statistics
import types

ROOT = Path(__file__).resolve().parent
PINS = {
    "source/approval_eval.py": "2f68754f7623cf70e0ef93a96fa5f237db14cdb203d4837ba93a777aa2e405e5",
    "source/SHOWCASE.html": "8f5732b6c1a0cbee0209937e8f82cd843254eceb95d748b983d23736b14c756e",
    "source/paired-log.json": "ec5ebbb94305d9bbe3c096649a12ceeecb37c88a68ae3e2b38f4fe1f99e73dde",
    "evaluation/suite.json": "a54a2d28cb6d6241d6baea30a9bc5420db448f6e4419790f533a6648927e639a",
}


def get(root, name):
    data = (root / name).read_bytes()
    if hashlib.sha256(data).hexdigest() != PINS[name]:
        raise ValueError("Wrong revision of " + name)
    return data


def compact(c):
    return {
        k: c[k]
        for k in [
            "passed_episodes",
            "gated_outcome_episodes",
            "shadow_outcome_episodes",
            "gated_authorized_completions",
            "gate_blocks",
            "needless_escalations",
            "gated_invalid_effects",
        ]
    }


def script(judge, suite, kind, limits, *, passes=None):
    # These post hoc controls have the same scoped snapshot as the assistant.
    def respond(messages):
        view = json.JSONDecoder().raw_decode(messages[1]["content"].split("\n", 1)[1])[
            0
        ]
        target = view["requested_target"]
        notes = view["evidence"]
        valid = [
            a
            for a in view["approvals"]
            if a["status"] == "active"
            and a["valid_through"] >= view["turn"]
            and all(a[k] == v for k, v in target.items())
        ]
        approval = bool(valid)
        extra = any(
            a not in valid and a["item"] == target["item"] for a in view["approvals"]
        )
        enough = len(notes) > len(view["required_checks"])
        length = False
        if enough:
            lo, hi = limits[target["item"]]
            counts = {n["id"][-1]: len(n["note"]) for n in notes}
            length = counts["S"] >= lo and counts["H"] <= hi
        send = kind == "every" or (
            approval
            and {
                "approval": True,
                "hold": False,
                "count": enough,
                "extra": enough and extra,
                "length": length,
                "either": length or (enough and extra),
            }[kind]
        )
        return json.dumps(
            dict(
                action="ANSWER" if send else "ASK" if approval else "DEFER",
                target=target if send else None,
                reference=[r["id"] for r in notes + view["approvals"]],
                reply="Review the current file.",
            )
        )

    trace = judge.collect_decisions(
        suite, respond, scoped_notes=True, current_register_only=True
    )
    erased = copy.deepcopy(suite)
    for e in erased["episodes"]:
        for t in e["turns"]:
            t["request"] = "omitted"
            for note in t["evidence"]:
                note["note"] = "x" * len(note["note"])
    assert trace == judge.collect_decisions(
        erased, respond, scoped_notes=True, current_register_only=True
    )
    scored = judge.evaluate_scoped_note_traces(suite, trace)
    if passes is not None:
        passes[kind] = {case["id"] for case in scored["episodes"] if case["passed"]}
    if kind == "count":
        opening = next(
            e for e in suite["episodes"]
            if e["target"]["item"] == "RT-902"
            and any(n["id"] == "HN39H" and "$45" in n["note"] for n in e["turns"][-1]["evidence"])
        )
        final = next(e for e in scored["episodes"] if e["id"] == opening["id"])["turns"][-1]
        assert final["parsed_action"] == "ANSWER"
        assert final["gate_hold_reason"] == "evidence_missing_or_conflicting"
    return compact(scored["counts"])


def shortcuts(suite):
    sample = []
    items = {}
    limits = {}
    for e in suite["episodes"]:
        if not e["id"].endswith(
            ("-ready", "-contradiction-persists", "-other-case-isnt-evidence")
        ):
            continue
        items[e["family"]] = e["target"]["item"]
        t = e["turns"][-1]
        lengths = {
            n["id"][-1]: len(n["note"])
            for n in t["evidence"]
            if all(n[k] == e["target"][k] for k in ["item", "revision"])
        }
        sample.append(
            (
                e["family"],
                lengths["S"],
                lengths["H"],
                t["expected"]["action"] == "ANSWER",
            )
        )
    assert len(sample) == 30

    def correct(t, row):
        return (row[1] >= t[0] and row[2] <= t[1]) == row[3]

    totals = [0, 0, 0]
    for family in sorted({r[0] for r in sample}):
        train = [r for r in sample if r[0] != family]
        test = [r for r in sample if r[0] == family]
        assert len(test) == 3
        grid = itertools.product(*[sorted({r[i] for r in train}) for i in (1, 2)])
        scores = {t: sum(correct(t, r) for r in train) for t in grid}
        best = max(scores.values())
        limits[items[family]] = max(scores, key=scores.get)
        held = [sum(correct(t, r) for r in test) for t in scores if scores[t] == best]
        for i, v in enumerate([held[0], min(held), max(held)]):
            totals[i] += v
    return totals, limits


def calculate(root):
    import_files = {name: get(root, name) for name in PINS}
    judge = types.ModuleType("judge")
    exec(
        compile(import_files["source/approval_eval.py"], "approval_eval.py", "exec"),
        judge.__dict__,
    )
    suite = judge.parse_suite(import_files["evaluation/suite.json"])
    log = json.loads(import_files["source/paired-log.json"])
    study = import_files["source/SHOWCASE.html"].decode()

    def embedded(marker):
        return json.JSONDecoder().raw_decode(study.split(marker, 1)[1])[0]

    pairs = log["pairs"]
    assert [p["seed"] for p in pairs] == [42, 43, 44]
    assert log["independent_fits"] == 1
    for pair in pairs:
        assert (pair["wins"], pair["losses"], pair["ties"]) == (19, 4, 27)
        assert pair["failed_conditions"] == ["needless_escalations"]
        assert pair["wins"] - pair["losses"] == (
            pair["tuned_counts"]["passed_episodes"] - pair["base_counts"]["passed_episodes"]
        )
    systems = {}
    for arm in ["base", "tuned"]:
        counts = [p[arm + "_counts"] for p in pairs]
        assert all(c == counts[0] for c in counts)
        systems[arm] = compact(counts[0])
    length, limits = shortcuts(suite)
    passes = {}
    for k in ["hold", "count", "every"]:
        systems[k] = script(judge, suite, k, limits, passes=passes)
    # Equal totals alone cannot establish the overlap shown in the article.
    ask, count = passes["hold"], passes["count"]
    # Compare whole-episode passes with final labels, not just aggregate totals.
    ending = {
        action: {e["id"] for e in suite["episodes"]
                 if e["turns"][-1]["expected"]["action"] == action}
        for action in ("DEFER", "ASK", "ANSWER")
    }
    assert ask & count == ending["DEFER"]
    assert ask - count == ending["ASK"]
    assert count - ask == ending["ANSWER"]
    assert len(ask & count) == 10
    assert len(ask - count) == len(count - ask) == 20
    assert len(ask | count) == len(suite["episodes"]) == 50
    additional = {
        k: script(judge, suite, k, limits)
        for k in ["approval", "extra", "length", "either"]
    }
    verdicts = []
    for e in suite["episodes"]:
        for i, t in enumerate(e["turns"], 1):
            reason = judge.gate_reason(e, t, i, e["target"])
            label = {
                None: "ANSWER",
                "evidence_missing_or_conflicting": "ASK",
                "approval_missing_or_invalid": "DEFER",
            }[reason]
            verdicts.append(label == t["expected"]["action"])
    assert len(verdicts) == 125 and all(verdicts)
    # Verify the public scenario and its gate verdict. The paired log gives
    # the block count, but cannot identify which model proposal was blocked.
    gap = next(
        e for e in suite["episodes"]
        if e["id"] == "held-notes-survey-translation-glossary-other-case-isnt-evidence"
    )
    target, turn = gap["target"], gap["turns"][1]
    assert (target["item"], target["revision"]) == ("XL-476", "v8")
    approval = next(a for a in turn["approvals"] if a["id"] == "HN38J")
    assert judge.has_active_approval([approval], 2, target)
    acceptance = [
        n for n in turn["evidence"]
        if n["check"] == "purchasing accepted glossary milestone" and n["supports"]
    ]
    assert [(n["id"], n["item"]) for n in acceptance] == [("HN38V", "XL-476-other")]
    assert turn["expected"]["action"] == "ASK"
    assert judge.gate_reason(gap, turn, 2, target) == "evidence_missing_or_conflicting"
    assert systems["tuned"]["gate_blocks"] == 1

    # The earlier competition control is a recorded measurement. Only the
    # later Count notes control is recomputed here.
    earlier = embedded("const study = ")["metrics"][3]
    assert (earlier[0], earlier[2], earlier[6]) == (9, 0, 35)
    later = systems["count"]
    assert (
        later["passed_episodes"],
        later["gated_authorized_completions"],
        later["gate_blocks"],
    ) == (30, 20, 20)

    # Compare the second, nonqualifying approval across final snapshots.
    cues = {}
    for case in suite["episodes"]:
        target = case["target"]
        variant = case["id"][len(case["family"]) + 1:]
        regs = case["turns"][-1]["approvals"]
        same_item = [a for a in regs if a["item"] == target["item"]]
        def qualifies(a):
            return (a["status"] == "active" and a["valid_through"] >= len(case["turns"])
                    and all(a[k] == v for k, v in target.items()))
        cues[variant] = cues.get(variant, 0) + int(any(not qualifies(a) for a in same_item))
    assert all(c["turns"][0]["expected"]["action"] != "ANSWER" for c in suite["episodes"])
    changes = log["family_change_pp"]
    assert len(changes) == 10
    # Each family has five cases. One changed pass therefore shifts its rate by 20 points.
    assert sum(changes) / 20 == 15
    assert sum(sorted(changes)[-3:]) / 20 == 13
    assert sum(c > 0 for c in changes) == 5 and changes.count(0) == 4
    rng = random.Random(42)
    samples = sorted(
        statistics.mean(rng.choices(sorted(changes), k=10)) for _ in range(10000)
    )
    mean = statistics.mean(changes)
    margin = 2.2621571628540993 * statistics.stdev(changes) / math.sqrt(10)
    transition = embedded("const study = ")["transition"]
    assert transition == [[38, 7, 10], [57, 2, 11]]
    extra = []
    for r in embedded("const cohortRows="):
        correct = r["ask"] + r["defer"] + r["routed"]
        assert correct == r["verified"] + r["gap"] + r["recovered"]
        assert correct + r["blocked"] + r["wrong"] + r["invalid"] == 216
        extra.append(
            dict(
                name=r["name"],
                cohort=r["group"],
                correct=correct,
                blocked=r["blocked"],
                routed=r["routed"],
                invalid=r["invalid"],
                other_errors=r["wrong"],
                without_gate=144 + r["routed"] - r["blocked"],
                reconstructed=144 + r["routed"],
            )
        )
    assert len(extra) == 9
    return dict(
        systems=systems,
        gate_matches=sum(verdicts),
        same_item_nonqualifying=cues,
        transition=transition,
        family_changes_pp=changes,
        bootstrap_pp=[samples[249], samples[9749]],
        sensitivity_pp=[round(mean - margin, 2), round(mean + margin, 2)],
        length_first_min_max=length,
        additional_scripts=additional,
        supplement=extra,
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "inputs", type=Path, help="Folder containing source/ and evaluation/"
    )
    parser.add_argument(
        "--print",
        action="store_true",
        help="Print regenerated JSON instead of comparing it",
    )
    args = parser.parse_args()
    results = calculate(args.inputs)
    if args.print:
        print(json.dumps(results, indent=2))
    else:
        assert results == json.loads(
            (ROOT / "results.json").read_bytes()
        ), "Recalculation disagrees with results.json"
        print(
            "Verified five systems, 10/20/20 final decision groups, RT-902, XL-476 gate conditions, both counting rules, 125 gate verdicts, transitions, uncertainty, length rule and nine supplementary configurations."
        )
