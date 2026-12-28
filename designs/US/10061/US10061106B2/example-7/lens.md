# Zoom lens, 17 elements, 12.28 to 98 mm, f/4.07

- lens: US10061106B2/example-7
- source: US10061106B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.28 to 98
- f_number: 4.07
- half_field_deg: 41.73 to 6.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 17 elements and 6 aspheric surfaces. The focal length is 12.28 to 98 mm at f/4.07,
with a half field of 41.73 to 6.05 degrees. The table gives 3 positions.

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
| 1 | 12.28 | 4.07 | 41.725 | 0.6 | 34.88 | 2.51 | 6.02 |
| 2 | 34.63 | 4.09 | 16.87 | 21.63 | 11.37 | 11.36 | 12.62 |
| 3 | 98 | 4.07 | 6.05 | 52.68 | 1.3 | 19.52 | 12.43 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.33 | 2.3 | 1.85478 / 24.8 | element 1 |
| 2 | 66.183 | 7.33 | 1.497 / 81.54 | element 2 |
| 3 | infinity | 0.15 | air |  |
| 4 | 58.624 | 5.27 | 1.497 / 81.54 | element 3 |
| 5 | 170.722 | d5 | air |  |
| 6 | 199.597 | 1.5 | 1.88202 / 37.22 | element 4, asphere |
| 7 | 13.743 | 7.3 | air | asphere |
| 8 | -21.554 | 1.2 | 1.59282 / 68.62 | element 5 |
| 9 | 30.689 | 4.24 | 2.00069 / 25.46 | element 6 |
| 10 | -41.517 | 1.78 | air |  |
| 11 | -20.439 | 1.3 | 1.83481 / 42.73 | element 7 |
| 12 | -45.367 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 24.022 | 4 | 1.58313 / 59.38 | element 8, asphere |
| 15 | -5000 | 4.02 | air | asphere |
| 16 | 59.547 | 3.62 | 1.497 / 81.54 | element 9 |
| 17 | -43.776 | 0.5 | air |  |
| 18 | 46.99 | 1 | 1.91082 / 35.25 | element 10 |
| 19 | 15.619 | 3.51 | 1.497 / 81.54 | element 11 |
| 20 | 40.63 | 1.2 | air |  |
| 21 | 20.659 | 0.8 | 1.85478 / 24.8 | element 12 |
| 22 | 15.352 | 5.79 | 1.51633 / 64.06 | element 13 |
| 23 | -48.459 | d23 | air | asphere |
| 24 | 142.418 | 0.9 | 1.83481 / 42.73 | element 14 |
| 25 | 10.808 | 3.25 | 1.80809 / 22.76 | element 15 |
| 26 | 17.5 | d26 | air |  |
| 27 | 30 | 1.3 | 2.001 / 29.13 | element 16 |
| 28 | 19.978 | 10.08 | 1.51633 / 64.14 | element 17 |
| 29 | -30.675 | 10.84 | air | asphere |
| 30 | infinity | 4 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.77339E-06 | 7.59356E-08 | -2.74484E-10 | 4.67371E-13 |
| 7 | 0 | -2.40353E-05 | -2.17379E-08 | 4.85237E-10 | -3.05745E-12 |
| 14 | 0 | -7.74508E-06 | -3.08062E-08 | -3.85797E-10 | 0 |
| 15 | 0 | 1.67327E-05 | -3.37654E-08 | -4.42299E-10 | 0 |
| 23 | 0 | 1.2409E-05 | 4.13154E-09 | 2.08033E-11 | 0 |
| 29 | 0 | 8.38521E-07 | -4.73583E-08 | 6.37866E-11 | -3.10086E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.28 | mm | 0.0491 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 34.63 | mm | 0.139 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 98 | mm | 0.392 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
