# Zoom lens, 17 elements, 12.36 to 98.01 mm, f/4.08 to 4.09

- lens: US10061106B2/example-14
- source: US10061106B2
- example: Example 14, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.36 to 98.01
- f_number: 4.08 to 4.09
- half_field_deg: 41.51 to 6.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 17 elements and 6 aspheric surfaces. The focal length is 12.36 to 98.01 mm at f/4.08
to 4.09, with a half field of 41.51 to 6.07 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d23 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 12.36 | 4.08 | 41.505 | 0.85 | 38.1 | 2.36 | 4.45 |
| 2 | 34.63 | 4.08 | 16.865 | 26.38 | 14.21 | 10.34 | 12.89 |
| 3 | 98.01 | 4.09 | 6.065 | 54.59 | 1.3 | 20.9 | 13.36 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.366 | 2.5 | 1.85478 / 24.8 | element 1 |
| 2 | 68.468 | 7.1 | 1.497 / 81.54 | element 2 |
| 3 | infinity | 0.15 | air |  |
| 4 | 63.551 | 5.04 | 1.497 / 81.54 | element 3 |
| 5 | 181.501 | d5 | air |  |
| 6 | 3133.633 | 1.65 | 1.88227 / 37.18 | element 4, asphere |
| 7 | 15.184 | 7.37 | air | asphere |
| 8 | -21.101 | 1 | 1.59282 / 68.62 | element 5 |
| 9 | 40.498 | 4.73 | 2.00069 / 25.46 | element 6 |
| 10 | -36.316 | 1.25 | air |  |
| 11 | -20.635 | 1.2 | 1.83481 / 42.73 | element 7 |
| 12 | -40.395 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 23.84 | 4.55 | 1.58253 / 59.32 | element 8, asphere |
| 15 | -426.939 | 4.68 | air | asphere |
| 16 | 526.8 | 2.98 | 1.497 / 81.54 | element 9 |
| 17 | -39.013 | 0.5 | air |  |
| 18 | 67.963 | 1 | 1.91082 / 35.25 | element 10 |
| 19 | 17.675 | 5.85 | 1.497 / 81.54 | element 11 |
| 20 | -82.478 | 1.2 | air |  |
| 21 | 32.342 | 0.8 | 1.85478 / 24.8 | element 12 |
| 22 | 21.913 | 3.7 | 1.58253 / 59.32 | element 13 |
| 23 | -546.379 | d23 | air | asphere |
| 24 | 193.583 | 0.9 | 1.83481 / 42.73 | element 14 |
| 25 | 12.026 | 3.04 | 1.80809 / 22.76 | element 15 |
| 26 | 19.719 | d26 | air |  |
| 27 | 30 | 2.1 | 2.001 / 29.13 | element 16 |
| 28 | 20.365 | 9.83 | 1.51593 / 64.25 | element 17 |
| 29 | -31.797 | 13.21 | air | asphere |
| 30 | infinity | 4 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 6 | 0 | -6.31402E-06 | 1.94733E-07 | -8.23491E-10 | 1.3186E-12 | 0 | 0 |
| 7 | 0 | -3.04438E-05 | 1.02028E-07 | 1.01245E-09 | 2.84462E-13 | -6.2994E-14 | 1.34598E-16 |
| 14 | 0 | -1.14806E-05 | -4.58752E-08 | 9.39748E-11 | 5.17355E-13 | 0 | 0 |
| 15 | 0 | 1.22534E-05 | -6.09464E-08 | 1.78078E-10 | 3.23059E-13 | 0 | 0 |
| 23 | 0 | -5.23796E-07 | 8.34472E-09 | -5.40068E-11 | 0 | 0 | 0 |
| 29 | 0 | 5.10991E-06 | -4.20251E-08 | 6.43559E-11 | -1.58035E-13 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.36 | mm | 0.0494 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 34.63 | mm | 0.139 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 98.01 | mm | 0.392 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
