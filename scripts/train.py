from __future__ import annotations
from pathlib import Path
import argparse
import numpy as np

from cw_orl.utils.io import now_run_id, ensure_dir, write_yaml, write_json, git_commit_hash
from cw_orl.utils.seeding import seed_everything


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--out", type=str, default="runs")
    ap.add_argument("--note", type=str, default="")
    args = ap.parse_args()

    seed_everything(args.seed)

    run_dir = ensure_dir(Path(args.out) / now_run_id())
    config = {
        "seed": args.seed,
        "note": args.note,
        "git_commit": git_commit_hash(),
        "task": "smoke_test_minimal_run_artifacts",
    }
    write_yaml(run_dir / "config.yaml", config)

    # fake "training": generate a curve and summary metrics
    x = np.linspace(0.0, 0.5, 6)           # corruption rate grid
    y = 100.0 - 40.0 * x + np.random.normal(0, 1.0, size=len(x))  # fake score drop

    curve = [{"corruption_rate": float(a), "score": float(b)} for a, b in zip(x, y)]
    (run_dir / "curve.csv").write_text(
        "corruption_rate,score\n" + "\n".join(f"{r['corruption_rate']},{r['score']}" for r in curve),
        encoding="utf-8",
    )

    metrics = {
        "clean_score": float(y[0]),
        "auc_robust": float(np.trapezoid(y, x)),
        "n_points": int(len(x)),
    }
    write_json(run_dir / "metrics.json", metrics)

    print(f"[OK] wrote run artifacts to: {run_dir}")
    print(metrics)


if __name__ == "__main__":
    main()