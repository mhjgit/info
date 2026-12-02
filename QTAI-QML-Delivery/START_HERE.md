# QTAI course 4 — first iteration

Exploring quantum machine learning · 2 December 2026 · Morten Hjorth-Jensen

## Review the material

- `QTAI_QML_workbook.pdf`: 27 pages, eight lessons, 24 exercises with worked answers, glossary and sources.
- `QTAI_QML_slides.pdf`: 60 slides, including classroom prompts and measured results.
- `QTAI_QML_teaching_package.zip`: PDFs, editable LaTeX, three executed notebooks, Python implementation, a real MNIST subset, recorded results and instructor guidance. Extract the entire ZIP before running a notebook.
- `UPLOAD/doc/web/courses/exploring-qml/index.html`: the static course homepage, with lessons, downloads, experiment report and interactive lab.

The proposed format is two days with 11 hours of teaching and activities. Classical CNN material draws on FYS-STK4155 and FYS5429; quantum kernels and trainable circuits draw on FYS5419. The source map links the specific teaching files and primary research used.

The full ten-class CNN averaged 97.88% test accuracy across three initialisations. The quantum comparison is a separate balanced 3-versus-8 task with 600 training examples and four shared PCA-derived features. All quantum results are classical simulations. The material distinguishes prediction quality, sample complexity, hardware feasibility and computational advantage; it does not claim a demonstrated quantum speedup.

## Install into the correct website repository

The live website has **not** been changed. The prepared homepage includes the course 4 material link, but it will appear publicly only after the update is committed, pushed and deployed by GitHub Pages.

Your website repository is:

```text
/Users/mhjensen/PublicationsCV/QTAI
https://github.com/mhjensen/QTAI.git
```

The `Files` repository is a different repository and is not the publication destination.

The following commands use the delivery folder created on this computer. If you download and extract `QTAI_QML_delivery.zip` elsewhere, change the first path to the extracted delivery folder. Python 3.9 or newer is sufficient for installation.

First check the target, then copy the prepared update:

```sh
cd /Users/mhjensen/PublicationsCV/Files/QTAI-QML-Delivery
python3 apply_qml_update.py /Users/mhjensen/PublicationsCV/QTAI --check
python3 apply_qml_update.py /Users/mhjensen/PublicationsCV/QTAI
```

The script verifies the GitHub remote and every payload file before copying. It accepts the reviewed base version or an already-installed identical file, stops if an affected file has been edited, and saves previous versions of replaced files under `backups/` here. It copies only the listed update files and does not delete folders, commit or push. Unrelated repository files are retained.

Next inspect and publish from the QTAI checkout:

```sh
cd /Users/mhjensen/PublicationsCV/QTAI
git status --short
git diff -- doc/web/index.html
python3 tools/verify_qml_course.py
git add .gitignore doc/web/index.html doc/courses/exploring-qml doc/web/courses/exploring-qml tools/build_qml_course.py tools/build_qml_notebooks.py tools/execute_qml_notebooks.py tools/package_qml_course.py tools/verify_qml_course.py
git diff --cached --stat
git commit -m "Add Exploring quantum machine learning course"
git push origin main
```

These commands assume your usual `main` branch. Review `git status` before committing so unrelated staged changes are not included. If `git push` reports that the remote has advanced, reconcile the changes normally; do not force-push.

Once the GitHub Pages deployment completes, the intended addresses are:

- [Course 4 on the company website](https://mhjensen.github.io/QTAI/doc/web/index.html#course-qml) — expand the course to see its material link.
- [Course 4 homepage](https://mhjensen.github.io/QTAI/doc/web/courses/exploring-qml/index.html).

The existing course 1 link and files are retained. The new course needs no server, database, quantum-cloud account or build service. The browser lab illustrates overlap, resource counts and readout uncertainty; its sliders do not retrain the MNIST classifiers.

## Alternative delivery formats

`QTAI-QML-website-update.zip` contains only repository-relative update files. Merge its contents into the QTAI repository root, preserving the `doc/web/courses/exploring-qml/` hierarchy. The guarded script above is preferable because it checks for conflicting edits.

`QTAI-QML-course-update.patch` is an alternative Git binary patch against base commit `6ab179f76e23bbdf1ed872852b094b435c6f6c37`. Use the script, ZIP, or patch once; there is no need to apply all three.

The editable working checkout is `/Users/mhjensen/PublicationsCV/Files/QTAI-QML-work`, branch `add-exploring-qml`. This is separate from your publication checkout.

## Reproduction and checks

The downloadable package includes `requirements.txt`. The benchmark ran with Python 3.12.12, PyTorch 2.7.0 and NumPy 2.3.5 on CPU. The saved notebooks were also executed under Python 3.9.15, PyTorch 2.3.0.post100 and NumPy 1.22.3. The CNN notebook initially inspects the recorded training run and has an explicit switch for retraining. The other notebooks refit the kernels and train a small circuit on the bundled subset.

Verification covered the notebook executions, model-selection records, predictions and confusion matrices, parameter-shift and finite-difference gradients, joint measurement sampling, browser-lab arithmetic, 340 local links/assets/fragments, PDF compilation and rendered-page inspection. The installer was checked on a separate checkout, including protection against the wrong repository and conflicting edits. The website has been checked statically; an interactive browser layout review and live deployment check remain for publication.

Canonical lesson content and measured results live in `doc/courses/exploring-qml/`. The `tools/build_qml_course.py` and `tools/build_qml_notebooks.py` scripts regenerate the course. See that directory's README and the instructor guide for the complete workflow.
