"""Reproduce every result of this project from the raw file.

    python run_all.py path/to/KaggleV2-May-2016.csv          # about 1 hour (1,000 bootstrap resamples)
    python run_all.py path/to/KaggleV2-May-2016.csv --quick  # a few minutes (50 resamples), for a check;
                                                              # writes to results_quick/, never over results/

Step 1 chooses the definition of the no-show rate with the metric-definition-advisor skill
(git submodule in external/): writes results/definition (English) and results/definition_he.
Step 2 runs the sub-analysis (src/subanalysis.py): writes results/subanalysis, with the charts
in English, and the Hebrew charts in results/subanalysis_he.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXAMPLE = os.path.join(HERE, "external", "metric-definition-advisor", "examples", "noshow_neighbourhoods")


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    data = os.path.abspath(sys.argv[1])
    B = "50" if "--quick" in sys.argv else "1000"
    if not os.path.exists(os.path.join(EXAMPLE, "run_example.py")):
        sys.exit("The skill is missing: run  git submodule update --init  first.")
    res = os.path.join(HERE, "results_quick" if "--quick" in sys.argv else "results")
    for out, lang in (("definition", "en"), ("definition_he", "he")):
        subprocess.run([sys.executable, "run_example.py", data, B, os.path.join(res, out), lang],
                       cwd=EXAMPLE, check=True)
    sys.path.insert(0, os.path.join(HERE, "src"))
    import subanalysis
    with open(os.path.join(HERE, "src", "subanalysis.py"), "rb") as a, open(os.path.join(EXAMPLE, "subanalysis.py"), "rb") as b:
        if a.read() != b.read():
            print("warning: src/subanalysis.py differs from the copy in the skill's example; results may differ")
    subanalysis.run(data, os.path.join(res, "subanalysis"), int(B), "en")
    subanalysis.charts_from_csv(os.path.join(res, "subanalysis"), "he", os.path.join(res, "subanalysis_he"))
    print("Done. Results in", res)


if __name__ == "__main__":
    main()
