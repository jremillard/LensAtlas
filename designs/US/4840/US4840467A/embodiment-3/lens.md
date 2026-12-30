# Compact three-group zoom lens with one lens graded along the axis, embodiment 3

- lens: US4840467A/embodiment-3
- source: US4840467A
- example: Embodiment 3
- type: zoom lens
- elements: 11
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
- Stop: surface 11.
- Aperture: see the table.
- Field: not given in the text.
- Wavelengths: 0.4358, 0.5876 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d19 | d23 |
|---|---|---|---|---|---|
| 1 | 39.58 | 4.66 | 2.5 | 18.382 | 10.141 |
| 2 | 63.11 | not given | 6.889 | 9.092 | 32.1991 |
| 3 | 100.54 | 6.38 | 11.083 | 2.5 | 65.0093 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 348.884 | 1.5 | 1.83400/37.16 |  |
| 2 | 35.222 | 1.1 | air |  |
| 3 | 73.527 | 3.479 | 1.65844/50.86 |  |
| 4 | 4200.209 | 0.2 | air |  |
| 5 | 26.196 | 5.2 | 1.51821/65.04 |  |
| 6 | -75.68 | d6 | air |  |
| 7 | -32.768 | 1.3 | 1.78590/44.18 |  |
| 8 | 18.248 | 0.8 | air |  |
| 9 | 21.741 | 2.506 | 1.80518/25.43 |  |
| 10 | -908.077 | 9.823 | air |  |
| 11 | infinity | 1.913 | air | stop |
| 12 | -132.304 | 2.8 | 1.61484/51.17 |  |
| 13 | -26.305 | 0.1 | air |  |
| 14 | 28.521 | 4 | 1.58913/60.97 |  |
| 15 | -27.839 | 1.159 | air |  |
| 16 | -20.897 | 1.618 | gradient 1 |  |
| 17 | 39.246 | 2.362 | air |  |
| 18 | 178.074 | 3.286 | 1.57135/52.92 |  |
| 19 | -21.364 | d19 | air |  |
| 20 | -35.509 | 3.297 | 1.78472/25.68 |  |
| 21 | -18.181 | 1.507 | air |  |
| 22 | -17.065 | 1.601 | 1.78650/50.00 |  |
| 23 | 124.801 | d23 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5876 | N00 | 1.74077 |
| 1 | 0.5876 | N01 | -5E-03 |
| 1 | 0.4358 | N00 | 1.77589 |
| 1 | 0.4358 | N01 | -5.33E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.58 | mm | 0.158 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 63.11 | mm | 0.252 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 100.54 | mm | 0.402 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index changes along the axis. Lengths along the axis count from the front vertex of the
  gradient lens, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
