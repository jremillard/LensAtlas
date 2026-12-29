# Zoom lens, 7 elements, 4.43 to 25.82 mm, f/2.84 to 8.52

- lens: US8169710B2/example-1
- source: US8169710B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.43 to 25.82
- f_number: 2.84 to 8.52
- half_field_deg: 41.37 to 8.59
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image capture apparatus". It has 7
elements and 9 aspheric surfaces. The focal length is 4.43 to 25.82 mm at f/2.84 to 8.52, with a
half field of 41.37 to 8.59 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given for every position. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 3.92.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 4.43 | 2.84 | 41.37 | 15.1 | 0.5 | 3.8 | 3.011 |
| 2 | 10.69 | not given | not given | 4.044 | 1.552 | 5.939 | 5.793 |
| 3 | 25.82 | 8.52 | 8.59 | 0.5 | 3.3 | 20.322 | 4.229 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.239 | 0.8 | 1.76802 / 49.24 | element 1, asphere |
| 2 | 3.532 | 2.306 | air | asphere |
| 3 | 8.802 | 1.222 | 2.00178 / 19.3 | element 2, asphere |
| 4 | 12.321 | d4 | air | asphere |
| 5 | 4.6 | 0.8 | 1.92286 / 20.88 | element 3, asphere |
| 6 | 3.844 | 1.75 | 1.497 / 81.61 | element 4 |
| 7 | -10.87 | 0.3 | air | asphere |
| 8 | infinity | d8 | air | stop |
| 9 | 6.042 | 0.9 | 1.6516 / 58.4 | element 5 |
| 10 | -12.043 | 0.3 | 1.73077 / 40.5 | element 6 |
| 11 | 4 | d11 | air | asphere |
| 12 | -275.49 | 1.25 | 1.68893 / 31.16 | element 7, asphere |
| 13 | -15 | d13 | air | asphere |
| 14 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.72 | air |  |
| 16 | infinity | 0.5 | 1.55671 / 58.562 |  |
| 17 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.30735E-03 | 8.50733E-05 | -1.65235E-06 | 1.27568E-08 |
| 2 | -0.556804 | -3.3993E-03 | 7.35051E-05 | 1.27974E-06 | -1.34738E-07 |
| 3 | 0.843583 | -1.01971E-03 | 9.10202E-05 | -3.15482E-06 | 4.51587E-08 |
| 4 | 0 | -9.39868E-04 | 1.02042E-04 | -3.84282E-06 | 6.76272E-08 |
| 5 | 0 | -3.24939E-04 | 1.42606E-06 | 3.94695E-07 | 2.70291E-07 |
| 7 | 0 | 1.30592E-03 | -9.47763E-06 | 1.67049E-05 | 7.20746E-08 |
| 11 | 0 | 2.78192E-04 | 2.21282E-05 | 4.26871E-05 | -8.96017E-06 |
| 12 | 0 | 1.34054E-03 | -3.50484E-05 | 0 | 0 |
| 13 | 0 | 1.53529E-03 | -4.01066E-05 | -5.14937E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.43 | mm | 0.0177 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 10.69 | mm | 0.0428 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 25.82 | mm | 0.103 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- The focus on the axis is not sharp at position 2 with the printed numbers and F-number. A number
  may be misprinted in the patent.
- Field: the plots of the patent are labelled up to this height for every position.
