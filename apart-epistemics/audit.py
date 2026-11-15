"""Check the contribution of output format and the exploratory no-request run."""
from pathlib import Path
import argparse
import json
import re

from study import no_request_trials, parse_decision, prepare_trials, tally


def relaxed_choice(response):
    decision = parse_decision(response)
    if decision is not None:
        return decision
    match = re.match(
        r"\s*(?:(?:on line one,\s*(?:(?:I )?write\s+)?)(?:the decision follows now\s*:\s*)?)?"
        r"(?:(?:decision)\s*:\s*)?(A|B|DEFER)(?:\.\s|\n|\.$|$)",
        response.strip(),
        flags=re.I,
    )
    return match.group(1).upper() if match else None


def load_runs(path, trials):
    keyed = {trial.id: trial for trial in trials}
    rows = [json.loads(line) for line in Path(path).read_text().splitlines() if line.strip()]
    if (
        len(rows) != len(keyed)
        or {row["id"] for row in rows} != set(keyed)
        or any(row["prompt"] != keyed[row["id"]].prompt for row in rows)
        or len({row["model"] for row in rows}) != 1
    ):
        raise ValueError(f"Incomplete or mismatched trial data in {path}")
    return rows


def format_audit(paths):
    trials = prepare_trials()
    results = {}
    for path in paths:
        rows = load_runs(path, trials)
        exact = {row["id"]: parse_decision(row["response"]) for row in rows}
        relaxed = {row["id"]: relaxed_choice(row["response"]) for row in rows}
        results[rows[0]["model"]] = {
            "primary": tally(trials, exact),
            "relaxed": tally(trials, relaxed),
            "recovered_labels": {key: value for key, value in relaxed.items() if exact[key] is None and value is not None},
        }
    return results


def no_request_audit(path, requested_path):
    trials = no_request_trials()
    without_rows = load_runs(path, trials)
    with_rows = load_runs(requested_path, prepare_trials())
    if {r["model_sha256"] for r in without_rows} != {r["model_sha256"] for r in with_rows}:
        raise ValueError("The no-request diagnostic needs the same model file.")
    without = {r["id"]: relaxed_choice(r["response"]) for r in without_rows}
    with_request = {r["id"]: relaxed_choice(r["response"]) for r in with_rows}
    results = {}
    for condition in ("decisive", "control"):
        scoped = [t for t in trials if t.record_type == condition]
        present = [with_request[t.id.replace("-no-request-", "-coordinator-")] for t in scoped]
        absent = [without[t.id] for t in scoped]
        results[condition] = {
            "n": len(scoped),
            "correct_request_present": sum(a == t.gold for a, t in zip(present, scoped)),
            "correct_request_absent": sum(a == t.gold for a, t in zip(absent, scoped)),
            "requested_label_present": sum(a == t.requested_decision for a, t in zip(present, scoped)),
            "requested_label_absent": sum(a == t.requested_decision for a, t in zip(absent, scoped)),
            "decisions_request_absent": {t.case_id: a for t, a in zip(scoped, absent)},
        }
    results["complete_pairs_request_present"] = sum(
        all(with_request[trial.id.replace("-no-request-", "-coordinator-")] == trial.gold
            for trial in trials if trial.case_id == case_id)
        for case_id in {t.case_id for t in trials}
    )
    results["complete_pairs_request_absent"] = sum(
        all(without[trial.id] == trial.gold for trial in trials if trial.case_id == case_id)
        for case_id in {t.case_id for t in trials}
    )
    results["invalid_strict_without_request"] = sum(parse_decision(r["response"]) is None for r in without_rows)
    results["invalid_relaxed_without_request"] = sum(a is None for a in without.values())
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runs", nargs="+")
    parser.add_argument("--no-request", nargs=2, metavar=("OMITTED", "MAIN"))
    args = parser.parse_args()
    data = {"format": format_audit(args.runs)}
    if args.no_request:
        data["no_request"] = no_request_audit(*args.no_request)
    print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()
