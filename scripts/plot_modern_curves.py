#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Courbes modernes des metriques (mAP, precision, recall, F1) + courbes par classe.

Exemples:
  python scripts/plot_modern_curves.py
  python scripts/plot_modern_curves.py --results runs/train/epi_detection_session_003/results.csv
  python scripts/plot_modern_curves.py --class-metrics model_metrics.json --outdir output/curves
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import shutil

import pandas as pd
import matplotlib.pyplot as plt


def _safe_f1(precision: pd.Series, recall: pd.Series) -> pd.Series:
    denom = precision + recall
    return (2 * precision * recall / denom).where(denom != 0, other=0.0)


def _percent(series: pd.Series) -> pd.Series:
    return series * 100.0


def export_training_percent_csv(df: pd.DataFrame, f1: pd.Series, outdir: Path) -> None:
    out = pd.DataFrame(
        {
            "epoch": df["epoch"].astype(int),
            "mAP_0_5_pct": _percent(df["metrics/mAP_0.5"]),
            "mAP_0_5_0_95_pct": _percent(df["metrics/mAP_0.5:0.95"]),
            "precision_pct": _percent(df["metrics/precision"]),
            "recall_pct": _percent(df["metrics/recall"]),
            "f1_pct": _percent(f1),
        }
    )
    outdir.mkdir(parents=True, exist_ok=True)
    out.to_csv(outdir / "training_metrics_percent.csv", index=False)


def export_class_percent_csv(class_metrics: dict, outdir: Path) -> None:
    rows = []
    for cls, metrics in class_metrics.items():
        rows.append(
            {
                "class": cls,
                "precision_pct": metrics["precision"] * 100.0,
                "recall_pct": metrics["recall"] * 100.0,
                "mAP_0_5_pct": metrics["mAP_0_5"] * 100.0,
            }
        )
    out = pd.DataFrame(rows)
    outdir.mkdir(parents=True, exist_ok=True)
    out.to_csv(outdir / "class_metrics_percent.csv", index=False)


def plot_training_curves(results_path: Path, outdir: Path, fmt: str) -> None:
    df = pd.read_csv(results_path)
    df.columns = [c.strip() for c in df.columns]

    required_cols = [
        "epoch",
        "metrics/precision",
        "metrics/recall",
        "metrics/mAP_0.5",
        "metrics/mAP_0.5:0.95",
    ]
    missing = [c for c in required_cols if c not in df.columns]
    if missing:
        raise ValueError(f"Colonnes manquantes dans results.csv: {missing}")

    precision = df["metrics/precision"]
    recall = df["metrics/recall"]
    f1 = _safe_f1(precision, recall)

    export_training_percent_csv(df, f1, outdir)

    plt.style.use("seaborn-v0_8-whitegrid")
    palette = {
        "map05": "#1f77b4",
        "map95": "#ff7f0e",
        "prec": "#2ca02c",
        "rec": "#d62728",
        "f1": "#9467bd",
    }
    fig, axes = plt.subplots(1, 2, figsize=(14, 5), dpi=160)

    # Subplot 1: mAP curves
    ax = axes[0]
    ax.plot(
        df["epoch"],
        _percent(df["metrics/mAP_0.5"]),
        label="mAP@0.5",
        linewidth=2.4,
        color=palette["map05"],
        marker="o",
        markersize=3,
    )
    ax.plot(
        df["epoch"],
        _percent(df["metrics/mAP_0.5:0.95"]),
        label="mAP@0.5:0.95",
        linewidth=2.4,
        color=palette["map95"],
        marker="o",
        markersize=3,
    )
    ax.set_title("mAP par epoch (pourcentages)")
    ax.set_xlabel("Epoch")
    ax.set_ylabel("Score (%)")
    ax.set_ylim(0, 105)
    ax.legend(loc="lower right", frameon=True)
    ax.grid(alpha=0.25)

    # Annoter la derniere valeur
    last_epoch = int(df["epoch"].iloc[-1])
    last_map05 = _percent(df["metrics/mAP_0.5"]).iloc[-1]
    last_map95 = _percent(df["metrics/mAP_0.5:0.95"]).iloc[-1]
    ax.annotate(f"{last_map05:.2f}%", (last_epoch, last_map05), textcoords="offset points", xytext=(6, 6))
    ax.annotate(f"{last_map95:.2f}%", (last_epoch, last_map95), textcoords="offset points", xytext=(6, -12))

    # Subplot 2: Precision / Recall / F1
    ax = axes[1]
    ax.plot(
        df["epoch"],
        _percent(precision),
        label="Precision",
        linewidth=2.4,
        color=palette["prec"],
        marker="o",
        markersize=3,
    )
    ax.plot(
        df["epoch"],
        _percent(recall),
        label="Recall",
        linewidth=2.4,
        color=palette["rec"],
        marker="o",
        markersize=3,
    )
    ax.plot(
        df["epoch"],
        _percent(f1),
        label="F1-score",
        linewidth=2.4,
        color=palette["f1"],
        marker="o",
        markersize=3,
    )
    ax.set_title("Precision / Recall / F1 (pourcentages)")
    ax.set_xlabel("Epoch")
    ax.set_ylabel("Score (%)")
    ax.set_ylim(0, 105)
    ax.legend(loc="lower right", frameon=True)
    ax.grid(alpha=0.25)

    last_prec = _percent(precision).iloc[-1]
    last_rec = _percent(recall).iloc[-1]
    last_f1 = _percent(f1).iloc[-1]
    ax.annotate(f"{last_prec:.2f}%", (last_epoch, last_prec), textcoords="offset points", xytext=(6, 6))
    ax.annotate(f"{last_rec:.2f}%", (last_epoch, last_rec), textcoords="offset points", xytext=(6, -12))
    ax.annotate(f"{last_f1:.2f}%", (last_epoch, last_f1), textcoords="offset points", xytext=(6, -30))

    fig.suptitle("Courbes de performance du modele (training)", y=1.02, fontsize=14)
    fig.tight_layout()

    outdir.mkdir(parents=True, exist_ok=True)
    outpath = outdir / f"training_curves.{fmt}"
    fig.savefig(outpath, bbox_inches="tight")
    plt.close(fig)


def plot_class_curves(class_metrics_path: Path, outdir: Path, fmt: str) -> None:
    with class_metrics_path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    class_metrics = data.get("class_metrics", {})
    if not class_metrics:
        raise ValueError("class_metrics est vide dans model_metrics.json")

    export_class_percent_csv(class_metrics, outdir)

    classes = list(class_metrics.keys())
    precision = [class_metrics[c]["precision"] * 100.0 for c in classes]
    recall = [class_metrics[c]["recall"] * 100.0 for c in classes]
    map_05 = [class_metrics[c]["mAP_0_5"] * 100.0 for c in classes]

    plt.style.use("seaborn-v0_8-whitegrid")
    fig, ax = plt.subplots(figsize=(12, 5), dpi=160)
    palette = {
        "prec": "#2ca02c",
        "rec": "#d62728",
        "map": "#1f77b4",
    }

    x = range(len(classes))
    width = 0.25
    bars_prec = ax.bar([i - width for i in x], precision, width=width, label="Precision", color=palette["prec"])
    bars_rec = ax.bar(x, recall, width=width, label="Recall", color=palette["rec"])
    bars_map = ax.bar([i + width for i in x], map_05, width=width, label="mAP@0.5", color=palette["map"])

    ax.set_xticks(list(x))
    ax.set_xticklabels(classes, rotation=0)
    ax.set_ylim(0, 105)
    ax.set_title("Courbes par classe (Precision / Recall / mAP@0.5)")
    ax.set_ylabel("Score (%)")
    ax.legend(loc="lower right", frameon=True)
    ax.grid(alpha=0.25)

    def _label_bars(bars):
        for bar in bars:
            h = bar.get_height()
            ax.annotate(
                f"{h:.2f}%",
                (bar.get_x() + bar.get_width() / 2, h),
                ha="center",
                va="bottom",
                textcoords="offset points",
                xytext=(0, 4),
                fontsize=8,
            )

    _label_bars(bars_prec)
    _label_bars(bars_rec)
    _label_bars(bars_map)

    fig.tight_layout()
    outdir.mkdir(parents=True, exist_ok=True)
    outpath = outdir / f"class_curves.{fmt}"
    fig.savefig(outpath, bbox_inches="tight")
    plt.close(fig)


def plot_yolov5_curves(run_dir: Path, outdir: Path, fmt: str) -> None:
    curve_files = {
        "PR_curve.png": "PR Curve",
        "P_curve.png": "Precision Curve",
        "R_curve.png": "Recall Curve",
        "F1_curve.png": "F1 Curve",
    }

    found = []
    for fname in curve_files.keys():
        src = run_dir / fname
        if src.exists():
            outdir.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, outdir / fname)
            found.append(fname)

    if not found:
        print(f"[WARN] Aucune courbe YOLOv5 trouvee dans: {run_dir}")
        return

    # Grille moderne 2x2
    plt.style.use("seaborn-v0_8-whitegrid")
    fig, axes = plt.subplots(2, 2, figsize=(12, 8), dpi=160)
    axes = axes.flatten()

    for idx, (fname, title) in enumerate(curve_files.items()):
        ax = axes[idx]
        img_path = run_dir / fname
        if img_path.exists():
            img = plt.imread(img_path)
            ax.imshow(img)
            ax.set_title(title)
        else:
            ax.text(0.5, 0.5, f"Manquant: {fname}", ha="center", va="center")
        ax.axis("off")

    fig.suptitle("Courbes YOLOv5 (par classe, multi-lignes)", y=1.02, fontsize=14)
    fig.tight_layout()
    outpath = outdir / f"yolov5_curves_grid.{fmt}"
    fig.savefig(outpath, bbox_inches="tight")
    plt.close(fig)

    note = outdir / "yolov5_curves_note.txt"
    note.write_text(
        "Les chiffres exacts des courbes PR/P/R/F1 ne sont pas disponibles dans les PNG.\n"
        "Pour obtenir les valeurs exactes, il faut relancer la validation YOLOv5 en sauvegardant\n"
        "les donnees brutes (ex: pr.npy) ou exporter les tableaux depuis val.py.\n",
        encoding="utf-8",
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generer des courbes modernes (mAP, precision, recall, F1) et par classe."
    )
    parser.add_argument(
        "--results",
        type=Path,
        default=Path("runs/train/epi_detection_session_003/results.csv"),
        help="Chemin vers results.csv (YOLOv5).",
    )
    parser.add_argument(
        "--run-dir",
        type=Path,
        default=None,
        help="Dossier run YOLOv5 (contient PR_curve.png, P_curve.png, R_curve.png, F1_curve.png).",
    )
    parser.add_argument(
        "--class-metrics",
        type=Path,
        default=Path("model_metrics.json"),
        help="Chemin vers model_metrics.json (metriques par classe).",
    )
    parser.add_argument(
        "--outdir",
        type=Path,
        default=Path("output/curves"),
        help="Dossier de sortie des figures.",
    )
    parser.add_argument(
        "--format",
        choices=["png", "pdf", "svg"],
        default="png",
        help="Format de sortie.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    run_dir = args.run_dir
    if run_dir is None and args.results.exists():
        run_dir = args.results.parent

    if args.results.exists():
        plot_training_curves(args.results, args.outdir, args.format)
    else:
        print(f"[WARN] results.csv introuvable: {args.results}")

    if args.class_metrics.exists():
        plot_class_curves(args.class_metrics, args.outdir, args.format)
    else:
        print(f"[WARN] model_metrics.json introuvable: {args.class_metrics}")

    if run_dir is not None:
        plot_yolov5_curves(run_dir, args.outdir, args.format)

    print(f"OK - courbes generees dans: {args.outdir}")


if __name__ == "__main__":
    main()
