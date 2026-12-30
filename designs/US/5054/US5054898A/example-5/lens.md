# Fast video zoom lens with gradient glass, example 5

- lens: US5054898A/example-5
- source: US5054898A
- example: Example 5
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A very fast zoom lens for a video camera, with a zoom range of 5.7. One lens of the imaging group is
made of gradient glass, whose index changes along the axis. The table is scaled to a focal length of
100 at the wide end. From Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index of the gradients with the columns term and value: n(r, z) = sum of N_ij r^i z^j. The term
  N20 is the coefficient of r², N01 the one of z. r is the distance from the axis, z is measured
  from the vertex of the surface where the glass begins, positive to the right.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: see the table.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 100 | 1.22 | 24.5 | 21.5 | 257.5 | 37.91 |
| 2 | 280 | not given | not given | 196.44 | 60.72 | 59.75 |
| 3 | 570 | 1.39 | 4.5 | 269.14 | 29.3 | 18.47 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1656.78 | 22.73 | 1.80518/25.4 |  |
| 2 | 460.895 | 92.04 | 1.60311/60.7 |  |
| 3 | -1206.452 | 1.7 | air |  |
| 4 | 355.491 | 51.14 | 1.69680/55.5 |  |
| 5 | 1154.93 | d5 | air |  |
| 6 | 971.15 | 11.36 | 1.77250/49.6 |  |
| 7 | 155.806 | 43.84 | air |  |
| 8 | -202.438 | 11.36 | 1.73500/49.8 |  |
| 9 | 213.71 | 36.36 | 1.84666/23.9 |  |
| 10 | -2717.151 | d10 | air |  |
| 11 | -276.943 | 11.36 | 1.69680/55.5 |  |
| 12 | 15112.843 | d12 | air |  |
| 13 | 621.683 | 47.73 | 1.71300/53.8 |  |
| 14 | -310.849 | 2.27 | air |  |
| 15 | infinity | 68.18 | 1.51633/64.1 |  |
| 16 | infinity | 77.84 | air |  |
| 17 | 196.329 | 30.11 | gradient 1 |  |
| 18 | 345.805 | 215.91 | air |  |
| 19 | 471.294 | 12.5 | 1.80518/25.4 |  |
| 20 | 128.728 | 30.68 | air |  |
| 21 | 477.444 | 34.09 | 1.51633/64.1 |  |
| 22 | -332.339 | 1.14 | air |  |
| 23 | 115.479 | 44.32 | 1.72000/50.2 |  |
| 24 | 1068.278 | 22.73 | air |  |
| 25 | infinity | 62.5 | 1.51633/64.1 |  |
| 26 | infinity | 8.051616 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5876 | N00 | 1.88867 |
| 1 | 0.5876 | N01 | -4.15256E-03 |
| 1 | 0.5876 | N02 | -1.53134E-05 |
| 1 | 0.5876 | N03 | 2.05803E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 280 | mm | 1.12 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 570 | mm | 2.28 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 100 at the short end, as in the patent.
- For the lens graded along the axis the distance counts from its front vertex, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
