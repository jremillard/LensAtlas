# Wide-angle zoom lens with gradient glass, first group negative, example 5

- lens: US4907866A/example-5
- source: US4907866A
- example: Example 5
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a 35 mm camera that starts at a wide angle. The front group is negative, the next
one positive, and their distance shrinks for long focal lengths. Two lenses are made of gradient
glass, whose index changes with the distance from the axis or along it. This saves lenses. The table
is scaled to a focal length of 100 at the wide end. From Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index of the gradients with a column N0: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance
  from the axis. It does not change along the axis.
- Index of the gradients with the columns term and value: n(r, z) = sum of N_ij r^i z^j. The term
  N20 is the coefficient of r², N01 the one of z. r is the distance from the axis, z is measured
  from the vertex of the surface where the glass begins, positive to the right.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4358, 0.5876 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d14 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 4 | 37.7 | 151.97 | 8.9 | 36.9 | 177.132 |
| 2 | 170 | 4 | not given | 66.61 | 30.05 | 21.59 | 203.249 |
| 3 | 286 | 4 | 14.3 | 22.68 | 56.72 | 2.15 | 246.625 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 208.122 | 6.65 | gradient 1 |  |
| 2 | 119.274 | 26.55 | air |  |
| 3 | -1601.647 | 9.04 | gradient 2 |  |
| 4 | 193.189 | d4 | air |  |
| 5 | 238.052 | 4.24 | 1.80518/25.4 |  |
| 6 | 111.949 | 22.27 | 1.62299/58.2 |  |
| 7 | -207.988 | 10.15 | air |  |
| 8 | 94.43 | 15.5 | 1.62299/58.2 |  |
| 9 | 440.545 | d9 | air |  |
| 10 | 520.349 | 11.96 | 1.74077/27.8 |  |
| 11 | -72.653 | 3.44 | 1.77250/49.6 |  |
| 12 | 127.096 | 9.59 | air |  |
| 13 | -100.777 | 3.13 | 1.62299/58.2 |  |
| 14 | 1811.221 | d14 | air |  |
| 15 | -606.224 | 6.3 | 1.71300/53.8 |  |
| 16 | -134.67 | 1.31 | air |  |
| 17 | -2417.433 | 3.1 | 1.80518/25.4 |  |
| 18 | 103.456 | 23.56 | 1.51633/64.1 |  |
| 19 | -199.361 | 1.61 | air |  |
| 20 | 419.198 | 17.53 | 1.60300/65.5 |  |
| 21 | -206.99 | d21 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.60311 | 3.21212E-06 | -3.17685E-09 | 3.9189E-13 | -2.59985E-17 |
| 1 | 0.4358 | 1.61539 | 1.20257E-06 | -2.07249E-09 | 8.60312E-14 | 2.56331E-18 |

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 2 | 0.5876 | N00 | 1.762 |
| 2 | 0.5876 | N01 | 8.48492E-05 |
| 2 | 0.5876 | N02 | 1.98427E-07 |
| 2 | 0.5876 | N03 | 5.47972E-10 |
| 2 | 0.5876 | N04 | 4.88103E-12 |
| 2 | 0.4358 | N00 | 1.78633 |
| 2 | 0.4358 | N01 | -1.18722E-03 |
| 2 | 0.4358 | N02 | -1.1089E-06 |
| 2 | 0.4358 | N03 | -6.26883E-09 |
| 2 | 0.4358 | N04 | 8.38526E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 170 | mm | 0.5 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 286 | mm | 0.5 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Corrected after a second look at the text: N3 and N4 of gradient 1 had been filed as terms of
  gradient 2, and the own terms N03 and N04 of gradient 2 were missing.
- Lengths are for a focal length of 100 at the short end, as in the patent.
- For the lens graded along the axis the distance counts from its front vertex, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
