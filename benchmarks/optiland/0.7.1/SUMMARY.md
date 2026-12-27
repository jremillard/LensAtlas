# optiland 0.7.1: results

Written by `benchmarks/run.py`. The causes and reasons of the misses come from [causes.csv](causes.csv).

| values | pass | fail | unsupported | error |
|---|---|---|---|---|
| printed | 77 | 17 | 0 | 0 |
| read from plots | 21 | 2 | 0 | 0 |
| from Zemax reports | 0 | 0 | 0 | 0 |
| all | 98 | 19 | 0 | 0 |

| lens | pass | fail | unsupported | error | misses |
|---|---|---|---|---|---|
| [US/4286/US4286844A/table-1](US/4286/US4286844A/table-1.csv) | 2 | 2 | 0 | 0 | `petzval`, `astig45` |
| [US/4342/US4342503A/table-1](US/4342/US4342503A/table-1.csv) | 3 | 2 | 0 | 0 | `image`, `d80_axis` |
| [US/5235/US5235464A/comparison-2](US/5235/US5235464A/comparison-2.csv) | 5 | 2 | 0 | 0 | `f`, `ih` |
| [US/5251/US5251063A/table-1](US/5251/US5251063A/table-1.csv) | 15 | 0 | 0 | 0 |  |
| [US/5880/US5880879A/table-1](US/5880/US5880879A/table-1.csv) | 8 | 1 | 0 | 0 | `focus3` |
| [US/6310/US6310731B1/table-1](US/6310/US6310731B1/table-1.csv) | 5 | 0 | 0 | 0 |  |
| [US/8810/US8810903B2/example-1](US/8810/US8810903B2/example-1.csv) | 13 | 3 | 0 | 0 | `max1`, `max3`, `rms` |
| [US/9128/US9128273B2/example-1](US/9128/US9128273B2/example-1.csv) | 17 | 0 | 0 | 0 |  |
| [US/9678/US9678314B2/embodiment-1](US/9678/US9678314B2/embodiment-1.csv) | 9 | 2 | 0 | 0 | `ih`, `dist10` |
| [papers/2023/10.3390_mi15010064/table-1](papers/2023/10.3390_mi15010064/table-1.csv) | 21 | 7 | 0 | 0 | `inc5`, `inc10`, `inc15`, `inc20`, `inc25`, `inc32`, `nay32` |

## Misses

| lens | id | expected | tolerance | result | cause | reason |
|---|---|---|---|---|---|---|
| US/4286/US4286844A/table-1 | `petzval` | 188.3 mm | 0.75 | 187.124 | source | Three-digit radii. The rounding moves this value by about 1.2 either way. RayOptics gives the same 187.12. |
| US/4286/US4286844A/table-1 | `astig45` | 0.12 mm | 0.02 | 4.31082 | source | The eye relief is only given as "approximately 1.4F", and the value depends strongly on it. RayOptics gives the same 4.31. |
| US/4342/US4342503A/table-1 | `image` | 0.0059 units | 0.01 | -0.117431 | source | The printed back focus is too long by the thickness of the front element. RayOptics agrees. |
| US/4342/US4342503A/table-1 | `d80_axis` | 24 arcsec | 3 | 19.4211 | source | The patent does not say for which image plane or wavelength weights its 24 arc seconds hold. The best plane gives 19.4, and 0.001 units beside it the spot is 3 to 5 larger. RayOptics gives 19.5. |
| US/5235/US5235464A/comparison-2 | `f` | 50.0 mm | 0.2 | 50.4111 | package | The last step through a gradient lens is a straight line, which makes the rays bend too little. The error depends on the step size: `f` is 50.411 with the default of 0.1 mm, 50.035 with 0.01 and 49.999 with 0.001. A separate integration gives 49.999. Fixed in Optiland's main branch at 3758e82, which gives 49.999 with the default step. |
| US/5235/US5235464A/comparison-2 | `ih` | 21.6 mm | 0.22 | 21.8328 | package | The last step through a gradient lens is a straight line, which makes the rays bend too little. The error depends on the step size: `f` is 50.411 with the default of 0.1 mm, 50.035 with 0.01 and 49.999 with 0.001. A separate integration gives 49.999. Fixed in Optiland's main branch at 3758e82, which gives 49.999 with the default step. |
| US/5880/US5880879A/table-1 | `focus3` | -0.063 mm | 0.015 | -0.0459517 | source | Misses by 0.002 mm. The patent does not give the indices, so published ones are used. RayOptics gives the same value. |
| US/8810/US8810903B2/example-1 | `max1` | 22.55 deg | 0.1 | 22.6542 | source | The patent does not say which rays or object points it means. `max1` misses by 0.004 degrees. A separate ray tracer gives the same values. |
| US/8810/US8810903B2/example-1 | `max3` | 13.90 deg | 0.1 | 13.5256 | source | The patent does not say which rays or object points it means. `max1` misses by 0.004 degrees. A separate ray tracer gives the same values. |
| US/8810/US8810903B2/example-1 | `rms` | 0.02 waves | 0.005 | 0.650475 | source | The tilts are printed to 0.001 degrees, which is too coarse. Turning mirror 6 by 0.00035 degrees brings 0.65 down to 0.026 waves. A separate ray tracer agrees. |
| US/9678/US9678314B2/embodiment-1 | `ih` | 2.897 mm | 0.058 | nan | package | At 40.25 degrees the ray is lost and the result is not a number. Optiland puts it on the wrong crossing of an aspheric surface. RayOptics gives 2.8978 and 1.57, both correct. Still so in Optiland's main branch at 3758e82. A proposed fix gives the same values as RayOptics. |
| US/9678/US9678314B2/embodiment-1 | `dist10` | 1.5 % | 0.3 | nan | package | At 40.25 degrees the ray is lost and the result is not a number. Optiland puts it on the wrong crossing of an aspheric surface. RayOptics gives 2.8978 and 1.57, both correct. Still so in Optiland's main branch at 3758e82. A proposed fix gives the same values as RayOptics. |
| papers/2023/10.3390_mi15010064/table-1 | `inc5` | 5.24354 deg | 0.1 | 5.46309 | unknown | The angles in Table 4 of the paper do not follow from its Table 1. RayOptics gives the same values as Optiland, and the 21 other values of the paper match. See the notes in its `lens.md`. |
| papers/2023/10.3390_mi15010064/table-1 | `inc10` | 9.79328 deg | 0.1 | 10.2214 | unknown | The angles in Table 4 of the paper do not follow from its Table 1. RayOptics gives the same values as Optiland, and the 21 other values of the paper match. See the notes in its `lens.md`. |
| papers/2023/10.3390_mi15010064/table-1 | `inc15` | 13.71356 deg | 0.1 | 14.3155 | unknown | The angles in Table 4 of the paper do not follow from its Table 1. RayOptics gives the same values as Optiland, and the 21 other values of the paper match. See the notes in its `lens.md`. |
| papers/2023/10.3390_mi15010064/table-1 | `inc20` | 16.20176 deg | 0.1 | 16.9018 | unknown | The angles in Table 4 of the paper do not follow from its Table 1. RayOptics gives the same values as Optiland, and the 21 other values of the paper match. See the notes in its `lens.md`. |
| papers/2023/10.3390_mi15010064/table-1 | `inc25` | 15.6627 deg | 0.1 | 16.4824 | unknown | The angles in Table 4 of the paper do not follow from its Table 1. RayOptics gives the same values as Optiland, and the 21 other values of the paper match. See the notes in its `lens.md`. |
| papers/2023/10.3390_mi15010064/table-1 | `inc32` | 8.54314 deg | 0.1 | 9.26606 | unknown | The angles in Table 4 of the paper do not follow from its Table 1. RayOptics gives the same values as Optiland, and the 21 other values of the paper match. See the notes in its `lens.md`. |
| papers/2023/10.3390_mi15010064/table-1 | `nay32` | 0.1408 | 0.001 | 0.142317 | unknown | The angles in Table 4 of the paper do not follow from its Table 1. RayOptics gives the same values as Optiland, and the 21 other values of the paper match. See the notes in its `lens.md`. |
