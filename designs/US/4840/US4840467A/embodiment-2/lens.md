# Compact three-group zoom lens with one lens graded along the axis, embodiment 2

- lens: US4840467A/embodiment-2
- source: US4840467A
- example: Embodiment 2
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a compact 35 mm camera with three groups. The index of one lens changes along the
axis, which acts like an aspheric surface. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index of the gradients with the columns term and value: n(r, z) = sum of N_ij r^i z^j. The term
  N20 is the coefficient of r², N01 the one of z. r is the distance from the axis, z is measured
  from the vertex of the surface where the glass begins, positive to the right.

## System

- Object at infinity.
- Stop: surface 13.
- Aperture: see the table.
- Field: not given in the text.
- Wavelengths: 0.4358, 0.5876 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d21 | d25 |
|---|---|---|---|---|---|
| 1 | 39.52 | 4.66 | 2.037 | 16.31 | 10.1292 |
| 2 | 63.11 | not given | 5.521 | 8.204 | 30.9636 |
| 3 | 100.8 | 6.38 | 9.611 | 2.5 | 61.3896 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 348.884 | 1.5 | 1.84666/23.88 |  |
| 2 | 45.104 | 0.88 | air |  |
| 3 | 68.824 | 3.479 | 1.65100/56.15 |  |
| 4 | 451.324 | 0.2 | air |  |
| 5 | 35.144 | 4.5 | 1.51602/56.80 |  |
| 6 | -61.676 | d6 | air |  |
| 7 | -40.245 | 1.3 | 1.72916/54.68 |  |
| 8 | 22.905 | 0.8 | air |  |
| 9 | 23.093 | 2.506 | 1.80518/25.43 |  |
| 10 | 366.246 | 1.9 | air |  |
| 11 | -23.252 | 1.3 | 1.77250/49.66 |  |
| 12 | -30.419 | 8.863 | air |  |
| 13 | infinity | 1.913 | air | stop |
| 14 | -85.767 | 2.8 | 1.61293/37.00 |  |
| 15 | -26.666 | 0.1 | air |  |
| 16 | 28.014 | 3.285 | 1.58913/60.97 |  |
| 17 | -33.501 | 1.159 | air |  |
| 18 | -20.032 | 1.618 | gradient 1 |  |
| 19 | 36.37 | 2.362 | air |  |
| 20 | 62.364 | 3.286 | 1.56873/63.16 |  |
| 21 | -20.778 | d21 | air |  |
| 22 | -33.699 | 3.297 | 1.78472/25.68 |  |
| 23 | -18.888 | 2.207 | air |  |
| 24 | -17.065 | 1.601 | 1.78590/44.18 |  |
| 25 | 102.469 | d25 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5876 | N00 | 1.70545 |
| 1 | 0.5876 | N01 | -5E-03 |
| 1 | 0.4358 | N00 | 1.73626 |
| 1 | 0.4358 | N01 | -5.33E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.52 | mm | 0.158 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 63.11 | mm | 0.252 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 100.8 | mm | 0.403 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index changes along the axis. Lengths along the axis count from the front vertex of the
  gradient lens, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
