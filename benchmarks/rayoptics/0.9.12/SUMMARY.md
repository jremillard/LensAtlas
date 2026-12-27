# rayoptics 0.9.12: results

Written by `benchmarks/run.py`. The causes and reasons of the misses come from [causes.csv](causes.csv).

| values | pass | fail | unsupported | error |
|---|---|---|---|---|
| printed | 65 | 11 | 18 | 0 |
| read from plots | 17 | 1 | 5 | 0 |
| from Zemax reports | 0 | 0 | 0 | 0 |
| all | 82 | 12 | 23 | 0 |

| lens | pass | fail | unsupported | error | misses |
|---|---|---|---|---|---|
| [US/4286/US4286844A/table-1](US/4286/US4286844A/table-1.csv) | 2 | 2 | 0 | 0 | `petzval`, `astig45` |
| [US/4342/US4342503A/table-1](US/4342/US4342503A/table-1.csv) | 3 | 2 | 0 | 0 | `image`, `d80_axis` |
| [US/5235/US5235464A/comparison-2](US/5235/US5235464A/comparison-2.csv) | 0 | 0 | 7 | 0 |  |
| [US/5251/US5251063A/table-1](US/5251/US5251063A/table-1.csv) | 15 | 0 | 0 | 0 |  |
| [US/5880/US5880879A/table-1](US/5880/US5880879A/table-1.csv) | 8 | 1 | 0 | 0 | `focus3` |
| [US/6310/US6310731B1/table-1](US/6310/US6310731B1/table-1.csv) | 5 | 0 | 0 | 0 |  |
| [US/8810/US8810903B2/example-1](US/8810/US8810903B2/example-1.csv) | 0 | 0 | 16 | 0 |  |
| [US/9128/US9128273B2/example-1](US/9128/US9128273B2/example-1.csv) | 17 | 0 | 0 | 0 |  |
| [US/9678/US9678314B2/embodiment-1](US/9678/US9678314B2/embodiment-1.csv) | 11 | 0 | 0 | 0 |  |
| [papers/2023/10.3390_mi15010064/table-1](papers/2023/10.3390_mi15010064/table-1.csv) | 21 | 7 | 0 | 0 | `inc5`, `inc10`, `inc15`, `inc20`, `inc25`, `inc32`, `nay32` |

## Misses

| lens | id | expected | tolerance | result | cause | reason |
|---|---|---|---|---|---|---|
| US/4286/US4286844A/table-1 | `petzval` | 188.3 mm | 0.75 | 187.124 | source | Three-digit radii. The rounding moves this value by about 1.2 either way. |
| US/4286/US4286844A/table-1 | `astig45` | 0.12 mm | 0.02 | 4.31082 | source | The eye relief is only given as "approximately 1.4F", and the value depends strongly on it. |
| US/4342/US4342503A/table-1 | `image` | 0.0059 units | 0.01 | -0.117435 | source | The printed back focus is too long by the thickness of the front element. |
| US/4342/US4342503A/table-1 | `d80_axis` | 24 arcsec | 3 | 19.5044 | source | The patent does not say for which image plane or wavelength weights its 24 arc seconds hold. |
| US/5880/US5880879A/table-1 | `focus3` | -0.063 mm | 0.015 | -0.0459517 | source | Misses by 0.002 mm. The patent does not give the indices, so published ones are used. |
| papers/2023/10.3390_mi15010064/table-1 | `inc5` | 5.24354 deg | 0.1 | 5.46309 | unknown | The angles in Table 4 of the paper do not follow from its Table 1. See the notes in its `lens.md`. |
| papers/2023/10.3390_mi15010064/table-1 | `inc10` | 9.79328 deg | 0.1 | 10.2214 | unknown | The angles in Table 4 of the paper do not follow from its Table 1. See the notes in its `lens.md`. |
| papers/2023/10.3390_mi15010064/table-1 | `inc15` | 13.71356 deg | 0.1 | 14.3156 | unknown | The angles in Table 4 of the paper do not follow from its Table 1. See the notes in its `lens.md`. |
| papers/2023/10.3390_mi15010064/table-1 | `inc20` | 16.20176 deg | 0.1 | 16.9018 | unknown | The angles in Table 4 of the paper do not follow from its Table 1. See the notes in its `lens.md`. |
| papers/2023/10.3390_mi15010064/table-1 | `inc25` | 15.6627 deg | 0.1 | 16.4824 | unknown | The angles in Table 4 of the paper do not follow from its Table 1. See the notes in its `lens.md`. |
| papers/2023/10.3390_mi15010064/table-1 | `inc32` | 8.54314 deg | 0.1 | 9.26616 | unknown | The angles in Table 4 of the paper do not follow from its Table 1. See the notes in its `lens.md`. |
| papers/2023/10.3390_mi15010064/table-1 | `nay32` | 0.1408 | 0.001 | 0.142317 | unknown | The angles in Table 4 of the paper do not follow from its Table 1. See the notes in its `lens.md`. |
