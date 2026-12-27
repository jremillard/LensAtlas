# RayOptics 0.9.12: why values miss

12 of the 94 values that could be calculated miss. None is a fault of RayOptics: Optiland gives the
same values. 23 more values belong to two lenses that RayOptics cannot represent.

## Source

| lens | id | cause |
|---|---|---|
| US4286844A/table-1 | `petzval` | Three-digit radii. The rounding moves this value by about 1.2 either way. |
| US4286844A/table-1 | `astig45` | The eye relief is only given as "approximately 1.4F", and the value depends strongly on it. |
| US4342503A/table-1 | `image` | The printed back focus is too long by the thickness of the front element. |
| US4342503A/table-1 | `d80_axis` | The patent does not say for which image plane or wavelength weights its 24 arc seconds hold. |
| US5880879A/table-1 | `focus3` | Misses by 0.002 mm. The patent does not give the indices, so published ones are used. |

## Unknown

| lens | id | cause |
|---|---|---|
| 10.3390_mi15010064/table-1 | `inc5` to `inc32`, `nay32` | The angles in Table 4 of the paper do not follow from its Table 1. See the notes in its `lens.md`. |

## Not supported

| lens | missing |
|---|---|
| US5235464A/comparison-2 | gradient-index material |
| US8810903B2/example-1 | XY polynomial surface |
