# optiland 0.7.1: results

Written by `benchmarks/run.py`. The reasons for the misses are in [MISMATCHES.md](MISMATCHES.md).

| values | pass | fail | unsupported | error |
|---|---|---|---|---|
| printed | 77 | 17 | 0 | 0 |
| read from plots | 21 | 2 | 0 | 0 |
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

| lens | id | expected | tolerance | result |
|---|---|---|---|---|
| US/4286/US4286844A/table-1 | `petzval` | 188.3 mm | 0.75 | 187.124 |
| US/4286/US4286844A/table-1 | `astig45` | 0.12 mm | 0.02 | 4.31082 |
| US/4342/US4342503A/table-1 | `image` | 0.0059 units | 0.01 | -0.117431 |
| US/4342/US4342503A/table-1 | `d80_axis` | 24 arcsec | 3 | 19.4211 |
| US/5235/US5235464A/comparison-2 | `f` | 50.0 mm | 0.2 | 50.4111 |
| US/5235/US5235464A/comparison-2 | `ih` | 21.6 mm | 0.22 | 21.8328 |
| US/5880/US5880879A/table-1 | `focus3` | -0.063 mm | 0.015 | -0.0459517 |
| US/8810/US8810903B2/example-1 | `max1` | 22.55 deg | 0.1 | 22.6542 |
| US/8810/US8810903B2/example-1 | `max3` | 13.90 deg | 0.1 | 13.5256 |
| US/8810/US8810903B2/example-1 | `rms` | 0.02 waves | 0.005 | 0.650475 |
| US/9678/US9678314B2/embodiment-1 | `ih` | 2.897 mm | 0.058 | nan |
| US/9678/US9678314B2/embodiment-1 | `dist10` | 1.5 % | 0.3 | nan |
| papers/2023/10.3390_mi15010064/table-1 | `inc5` | 5.24354 deg | 0.1 | 5.46309 |
| papers/2023/10.3390_mi15010064/table-1 | `inc10` | 9.79328 deg | 0.1 | 10.2214 |
| papers/2023/10.3390_mi15010064/table-1 | `inc15` | 13.71356 deg | 0.1 | 14.3155 |
| papers/2023/10.3390_mi15010064/table-1 | `inc20` | 16.20176 deg | 0.1 | 16.9018 |
| papers/2023/10.3390_mi15010064/table-1 | `inc25` | 15.6627 deg | 0.1 | 16.4824 |
| papers/2023/10.3390_mi15010064/table-1 | `inc32` | 8.54314 deg | 0.1 | 9.26606 |
| papers/2023/10.3390_mi15010064/table-1 | `nay32` | 0.1408 | 0.001 | 0.142317 |
