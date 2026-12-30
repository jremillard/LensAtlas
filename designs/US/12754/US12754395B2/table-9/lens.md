# Camera lens, 6 elements, 12.4 mm

- lens: US12754395B2/table-9
- source: US12754395B2
- example: Table 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 6 elements and 12 aspheric surfaces. The focal length is 12.4 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 2.04.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.5752 | 0.8631 | 1.537 / 55.7 | element 1, asphere |
| 2 | 6.0232 | 0.2 | air | asphere |
| 3 | 5.3486 | 0.8001 | 1.537 / 55.7 | element 2, asphere |
| 4 | 5.3305 | 0.7164 | air | asphere |
| 5 | 6.5618 | 1.0395 | 1.537 / 55.7 | element 3, asphere |
| 6 | -9.8226 | 0.1917 | air | asphere |
| 7 | -7.0707 | 0.7942 | 1.620 / 25.9 | element 4, asphere |
| 8 | 5.4758 | 3.4089 | air | asphere |
| 9 | 15.7602 | 0.5706 | 1.679 / 19.2 | element 5, asphere |
| 10 | 493.0400 | 0.7046 | air | asphere |
| 11 | 3.5774 | 1.1625 | 1.537 / 55.7 | element 6, asphere |
| 12 | 3.2189 | 1.8397 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 | filter or cover glass |
| 14 | infinity | 0.9065 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.0241363 | 1.61007E-04 | -1.11236E-04 | -9E-06 | -1.1E-05 | 7.03485E-08 | 1.22724E-08 | -1.47646E-09 | 0 | 0 |
| 2 | 0.217275 | 6.8E-05 | -3.6E-05 | -4.3E-05 | 3E-06 | 1.1443E-07 | 6.59404E-09 | -6.81024E-10 | 0 | 0 |
| 3 | -2.40385 | -1.04574E-04 | 8E-05 | 5.7E-05 | 7E-06 | -1.91313E-07 | 1.65789E-09 | 9.05581E-09 | 3.09321E-09 | 0 |
| 4 | -3.44309 | -2.48709E-04 | -1.80565E-04 | -9.6E-05 | -1.3E-05 | 1E-06 | 6.39245E-08 | 1.00966E-08 | 9.16931E-09 | 6.94183E-09 |
| 5 | 0.452972 | -8.1E-05 | -2.45949E-04 | -7.8E-05 | -1.7E-05 | -4.47129E-07 | 7.43724E-08 | -2.0345E-08 | -4.90123E-08 | -3.50081E-08 |
| 6 | -0.134209 | 1.03764E-03 | 8.59886E-04 | 2.57213E-04 | 2.3E-05 | -7E-06 | -3E-06 | -1E-06 | -2.54852E-07 | -8.51933E-08 |
| 7 | -0.250018 | 7.72543E-04 | -1.04821E-04 | 2E-05 | 2.9E-05 | -1.7E-05 | -1E-06 | 5.55648E-09 | 2.52742E-07 | 2.87657E-07 |
| 8 | 7.49777 | 6.11142E-04 | -1.64899E-03 | -5.09402E-04 | -1.5E-05 | -1.8E-05 | 4E-06 | 1E-06 | 1E-06 | 2E-06 |
| 9 | 12.5204 | -3.18624E-03 | -4.64782E-04 | -5E-06 | 4E-06 | 2E-06 | 2.61276E-07 | -3.62716E-08 | -3.32058E-08 | -1.27029E-08 |
| 10 | 99 | -3.92654E-03 | 2.8E-05 | -9E-06 | 1.60168E-07 | 1E-06 | 1.64289E-07 | 2.15688E-08 | -8.38672E-09 | -8.98591E-09 |
| 11 | -2.02912 | 7.05886E-03 | 5.11971E-04 | 1.60795E-04 | -3E-05 | -4.99382E-07 | 2E-06 | -2.1769E-07 | -3.08058E-09 | -8.50459E-10 |
| 12 | -0.833433 | 8.3632E-03 | 5.60648E-04 | 1.64522E-04 | 4.07983E-05 | 8.73278E-06 | -1.46435E-06 | -5.44712E-07 | -6.86539E-08 | 3.30339E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.4 | mm | 0.0496 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
