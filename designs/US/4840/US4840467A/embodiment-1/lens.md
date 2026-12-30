# Compact three-group zoom lens with one lens graded along the axis, embodiment 1

- lens: US4840467A/embodiment-1
- source: US4840467A
- example: Embodiment 1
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
- Stop: surface 12.
- Aperture: see the table.
- Field: not given in the text.
- Wavelengths: 0.4358, 0.5876 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d20 | d24 |
|---|---|---|---|---|---|
| 1 | 39.49 | 4.6 | 1.251 | 17.796 | 10.9247 |
| 2 | 63.08 | not given | 7.865 | 10.257 | 28.9373 |
| 3 | 100.53 | 5.9 | 11.909 | 4.679 | 57.6598 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8331.05 | 1.5 | 1.80518/25.43 |  |
| 2 | 19.24 | 4.548 | gradient 1 |  |
| 3 | 140.928 | 0.049 | air |  |
| 4 | 25.392 | 3.894 | 1.54072/47.20 |  |
| 5 | -125.502 | d5 | air |  |
| 6 | -39.854 | 1.235 | 1.77250/49.66 |  |
| 7 | 16.677 | 1.867 | air |  |
| 8 | 30.625 | 3 | 1.80518/25.43 |  |
| 9 | -30.16 | 1.102 | air |  |
| 10 | -26.204 | 1.193 | 1.80440/39.58 |  |
| 11 | -105.34 | 5.9 | air |  |
| 12 | infinity | 2.123 | air | stop |
| 13 | 232.415 | 3.5 | 1.54771/62.83 |  |
| 14 | -18.611 | 0.06 | air |  |
| 15 | 31.073 | 4.391 | 1.56965/49.33 |  |
| 16 | -44.022 | 0.75 | air |  |
| 17 | -23.523 | 2.599 | 1.84666/23.88 |  |
| 18 | 30.171 | 2.86 | air |  |
| 19 | 58.53 | 3.2 | 1.60342/38.01 |  |
| 20 | -20.126 | d20 | air |  |
| 21 | -26.741 | 2.8 | 1.78472/25.68 |  |
| 22 | -17.489 | 1.902 | air |  |
| 23 | -17.166 | 1.75 | 1.77250/49.66 |  |
| 24 | 117.152 | d24 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5876 | N00 | 1.69957 |
| 1 | 0.5876 | N01 | -2.2036E-04 |
| 1 | 0.5876 | N02 | -2.7717E-05 |
| 1 | 0.5876 | N03 | 1.0158E-05 |
| 1 | 0.4358 | N00 | 1.72998 |
| 1 | 0.4358 | N01 | -2.3386E-04 |
| 1 | 0.4358 | N02 | -2.9993E-05 |
| 1 | 0.4358 | N03 | 1.0992E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.49 | mm | 0.158 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 63.08 | mm | 0.252 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 100.53 | mm | 0.402 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index changes along the axis. Lengths along the axis count from the front vertex of the
  gradient lens, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
