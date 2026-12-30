# Zoom lens with a shortened rear group of gradient glass, example 4

- lens: US4776679A/example-4
- source: US4776679A
- example: Example 4
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a 35 mm camera. One lens behind the stop is made of gradient glass. All four groups
move. The table is scaled to a focal length of 100 at the wide end. From Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4358, 0.5876 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 3.5 | 31 | 5.86 | 51.09 | 2.6 | 13.2 |
| 2 | 170 | not given | not given | 31.53 | 25.42 | 8.11 | 29.79 |
| 3 | 281 | 4.7 | 12 | 53.61 | 3.34 | 22.96 | 37.03 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 610.082 | 6.19 | 1.80518/25.4 |  |
| 2 | 173.207 | 21.62 | 1.60311/60.7 |  |
| 3 | -349.023 | 0.33 | air |  |
| 4 | 101.647 | 11 | 1.60311/60.7 |  |
| 5 | 239.823 | d5 | air |  |
| 6 | 1163.134 | 3.3 | 1.80400/46.6 |  |
| 7 | 46.748 | 14.33 | air |  |
| 8 | -111.152 | 3.16 | 1.83481/42.7 |  |
| 9 | 309.53 | 0.63 | air |  |
| 10 | 93.107 | 12.38 | 1.80518/25.4 |  |
| 11 | -97.659 | 2.17 | air |  |
| 12 | -67.211 | 3.16 | 1.80400/46.6 |  |
| 13 | -287.59 | d13 | air |  |
| 14 | infinity | 2.75 | air |  |
| 15 | 66.587 | 11 | 1.77250/49.6 |  |
| 16 | -604.172 | 0.28 | air |  |
| 17 | 83.03 | 6.88 | 1.62299/58.2 |  |
| 18 | 166.746 | 5.68 | air |  |
| 19 | 215.782 | 15.32 | gradient 1 |  |
| 20 | 78.172 | 5.64 | air |  |
| 21 | -205.827 | 6.88 | 1.67000/51.6 |  |
| 22 | -66.821 | d22 | air |  |
| 23 | infinity | d23 | air |  |
| 24 | -54.766 | 3.03 | 1.80400/46.6 |  |
| 25 | -561.478 | 11.55 | 1.63930/44.9 |  |
| 26 | -53.306 | 119.4817 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7552 | 1.6983E-04 | 6.66923E-08 | 9.0976E-14 | 6.82251E-15 |
| 1 | 0.4358 | 1.79132 | 1.86492E-04 | 6.90556E-08 | -1.6801E-12 | 1.04054E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 170 | mm | 0.68 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 281 | mm | 1.12 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the gradient glass in the row of surface 18, next to an air space of 5.68. It
  belongs to surface 19, whose thickness is 15.32: then the printed focal lengths come out right.
  The later patent US5054898A prints the same lens this way.
- Lengths are for a focal length of 100 at the short end, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
