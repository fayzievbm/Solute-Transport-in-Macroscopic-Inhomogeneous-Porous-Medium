# Solute Transport in Macroscopic Inhomogeneous Porous Medium

This repository contains the Python source and archived numerical results for the study [Mathematical Model of Solute Transport in Macroscopic Inhomogeneous Porous Medium Based on Multi-Stage Deposition Kinetics](https://www.preprints.org/manuscript/202609.0897).

## Files

- `Anora dastur/Anora1.py` is a directional finite-difference prototype with parameters set in the source. Its second half-step takes the upstream concentration along the streamwise axis from a saved half-step field. The second mobile sweep uses the intermediate low-mobility interface concentration, as specified in Equation (56) of the revised manuscript. The archived results predate these corrections.
- `Anora dastur/modulAnora.py` contains plotting functions.
- `Anora dastur/Anora 20062023/anora1.py` is the archived plotting script. It reads `dvu38a.txt` and `dvu39b.txt` with its current settings.
- `Anora dastur/Anora 20062023/` also contains raw `.out` files for runs 32, 33, 36, and 38, text tables, and PNG plots. The archived scripts and result files are included as supplied.

## Archived runs 32 and 33

| Run | Attachment coefficient `k_a` (s⁻¹) | Peak deposited concentration at 2000 s | Peak at 4000 s | Raw output |
| --- | ---: | ---: | ---: | --- |
| 32 | 0.022 | 0.029333 | 0.029333 | `dvu-1 32.out` |
| 33 | 0.032 | 0.042667 | 0.042667 | `dvu-1 33.out` |

Both cases use a porosity threshold of 0.25 and a deposited-concentration threshold of zero. To verify the deposition peaks, read the `eps` block for each time in the corresponding `.out` file. With initial porosity 0.25, the peak deposited concentration is `0.25 - min(eps)`. The minimum recorded porosities are 0.220667 for run 32 and 0.207333 for run 33 at both times.

## Using the Python files

The Python dependencies are NumPy, Matplotlib, and SciPy. To run the archived plotting script, make a working copy of `Anora dastur/Anora 20062023` and run `python anora1.py` from inside it. The script writes PNGs with filenames that already exist in the archive.

The archived fields are preserved for provenance and peak checks. The original Turbo Pascal source and input decks are unavailable. The corrected study regenerates the concentration and deposition figures with a separate conservative finite-volume solver, so the archived files should not be used as figure inputs for that revision. The linked Version 2 preprint describes the earlier finite-difference results.
