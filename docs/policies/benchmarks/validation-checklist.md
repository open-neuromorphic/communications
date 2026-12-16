# Validation checklist for hardware benchmark results

**Version 0.1, draft for review.** It came from open-neuromorphic/communications#153. It was written by one lab and is centred on wall-plug measurement of edge-inference hardware. It needs review from other measurement groups before anything is adopted.

**Purpose and governance.** Why these criteria exist, when they apply and who maintains them are set out in [README.md](README.md) in this folder. Discussion of the nuance belongs there; this checklist stays short and easy to follow.

**How to use it.** Each item is phrased as something a reader can check from what a study publishes. A listing shows which items a study meets. There is no single score and no "validated" label.

### A. Disclosure
**Required**
- [ ] **A1. Who and who paid.** Authors, affiliation, funding, and how the hardware was obtained (bought, loaned, donated by the vendor). Any vendor relationship stated.
- [ ] **A2. Vendor contact.** Whether the vendor saw the results before publication, and whether they asked for changes.

### B. What exactly was run
**Required**
- [ ] **B1. Full stack, with versions.** Chip and board revision, firmware, driver, runtime, compiler/quantizer, host OS and kernel, host CPU and memory.
- [ ] **B2. Every non-default setting** in the compiler, quantizer and runtime, plus the defaults that the authors found to change results (for example calibration sample count or "optimise away" passes).
- [ ] **B3. The model or workload artefact itself**, or a script that regenerates it bit for bit, and the dataset/version with its licence.

### C. Power and energy
**Required**
- [ ] **C1. Where it was measured.** Wall plug (whole system), board input rail, or chip rail, stated per number. A chip-rail or vendor-counter number is not presented as system energy.
- [ ] **C2. Idle counted.** Idle draw of the same system measured close to the run (before and after), reported next to the gross number, so a reader can get both "added" and "whole system" energy.
- [ ] **C3. The meter.** Make/model, sample rate, resolution, and any calibration or cross-check (for example two meters on one steady load).
- [ ] **C4. The raw power trace** (timestamped samples) published, with the run start/stop marks.

**Recommended**
- [ ] **C5. Host share.** What the host CPU was doing (feeding, pre/post-processing, checking) and, where possible, how much of the added power it accounts for (for example RAPL on x86).
- [ ] **C6. Data movement.** Energy or time for transfers across USB/PCIe/SPI reported separately where it can be isolated (for example a run with the host loop but no accelerator call).
- [ ] **C7. Vendor counters checked** against the external meter before being used at all.

### D. Correctness of outputs
**Required**
- [ ] **D1. What was checked, and how many.** The number of outputs compared against a reference, the reference (float model, software simulator, known-answer test), and the tolerance. "0 wrong of N" with N stated.
- [ ] **D2. Quantisation loss** against the same model in float, on the same evaluation set.

**Recommended**
- [ ] **D3. Long-run checking.** At least one sustained run (hours, not seconds) with every output checked, since some faults appear only after short tests pass.
- [ ] **D4. Known-answer tests** where possible (workloads whose correct output is exactly known), which separate hardware/toolchain faults from model accuracy.

### E. Baselines
**Required**
- [ ] **E1. A conventional baseline measured the same way**: a CPU and/or GPU (and, where it fits, a non-spiking low-power accelerator) on the same task, same meter, same idle handling.
- [ ] **E2. Results per useful unit** (joules per inference, per correct answer, per frame at a stated rate), not only peak operations per second or watts.

**Recommended**
- [ ] **E3. The baseline is a fair one**: a reasonable optimised implementation, named and versioned, not a straw man; say how much effort went into each side.

### F. Statistics and pre-registration
**Required**
- [ ] **F1. Repeats.** n ≥ 3 runs per configuration, with the spread, and the run order (interleaved or balanced, not all of A then all of B).
- [ ] **F2. Resolution.** The meter resolution and the idle drift between runs, so a reader can tell whether a difference is real.

**Recommended**
- [ ] **F3. Pre-registration.** The test and the pass/fail criterion written down (and timestamped, for example in a public commit) before the repeats are run.
- [ ] **F4. Negative and null results** reported, including configurations that failed or were dropped, and why.

### G. Openness
**Required**
- [ ] **G1. Code and data** for measurement and analysis under an open licence, with checksums.
- [ ] **G2. A citable, versioned archive** (DOI) for the exact data behind the published numbers.

**Recommended**
- [ ] **G3. A rerun recipe**: the commands that regenerate every table from the raw data.
- [ ] **G4. Independent check.** Has any result been reproduced by a second lab, or measured with a meter that the checking party controls? Name who checked and which results.

### H. Physical setup and thermals
**Recommended**
- [ ] **H1. Form factor.** Board or module size and volume, the cooling used (passive heatsink, fan), and mounting.
- [ ] **H2. Thermals.** Ambient temperature, chip or board temperature during the run, and whether it throttled.
- [ ] **H3. Sustained vs burst.** Performance and power once the system reaches thermal steady state, not only in the first seconds.

### S. Software and framework benchmarks (to be written)
Wanted from framework and simulator teams. What has to be disclosed and checked when the result is software speed or accuracy, not a hardware measurement.

### N. Event-driven workloads (to be written)
Wanted from neuromorphic hardware groups. A first suggestion: report energy and latency against the input event rate, not at one operating point. Report sparsity for the actual inputs. Report on-chip learning separately from inference.

## Notes
- **Hardware nobody else has.** Most of A, B, C, D, F and G can still be checked from published logs even when the chip can't be bought.
- **Evidence tiers** (from the #153 discussion): disclosed → artefacts open → independently reproduced (G4). A listing can show the highest tier a study reaches, next to the items it meets.

## Changelog
- **0.1 (draft).** v0 from the #153 comment of 2026-12-05. Changes since then:
  - The 2026-12-05 follow-up's additions were renumbered so the IDs no longer collide: the independent check is now G4, and form factor, thermals and sustained vs burst are now H1–H3.
  - Placeholder sections S and N were added for the review round.
  - Moved from `docs/initiatives/in-progress/` to `docs/policies/benchmarks/`, with a purpose and governance document ([README.md](README.md)) above it, as suggested in #153 on 2026-12-13.
