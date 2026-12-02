# Run by .github/workflows/tests.yml on every pull request to main, as `sh ci/run-tests.sh`.
# Keep `set -eu`, so a failing command fails the step.
set -eu
cd services/alpha
python3 -m unittest discover -p "test_*.py" -v
