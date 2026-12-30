# Camera lens, 5 elements, 14.9712 mm

- lens: US11415776B2/table-9
- source: US11415776B2
- example: Table 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.9712
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 5 elements and 10 aspheric surfaces. The focal length is 14.9712 mm.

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
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.6708423 | 1.898463 | 1.5315 / 55.66 | element 1, asphere |
| 2 | -21.20963 | 0.212169 | air | asphere |
| 3 | 23.99194 | 1.447475 | 1.6150 / 25.96 | element 2, asphere |
| 4 | 3.3601753 | 0.741854 | air | asphere |
| 5 | -9.931184 | 0.59547 | 1.6392 / 23.52 | element 3, asphere |
| 6 | -4.841635 | 0.261488 | air | asphere |
| 7 | -3.222737 | 0.671315 | 1.6150 / 25.96 | element 4, asphere |
| 8 | -4.874588 | 0.114264 | air | asphere |
| 9 | 3.5284184 | 1.341138 | 1.5441 / 56.11 | element 5, asphere |
| 10 | 4.0767714 | 1 | air | asphere |
| 11 | infinity | 0.21 | 1.5167 / 64.17 | filter or cover glass |
| 12 | infinity | 7.003334 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.59707661 | 8.6594E-04 | 2.209E-05 | 1.82E-06 | -4.8E-07 | 0 |
| 2 | 0 | 1.23613E-03 | -1.3526E-04 | -6.04E-06 | 1.08E-06 | 0 |
| 3 | 0 | -4.253E-03 | 8.918E-05 | 9.7E-07 | 1.34E-06 | 0 |
| 4 | 0 | -5.59248E-03 | -4.613E-05 | 1.0802E-04 | -9.54E-06 | 0 |
| 5 | 0 | 8.73119E-03 | -2.25383E-03 | 5.5094E-04 | -7.255E-05 | 0 |
| 6 | 0 | 8.1187E-04 | -2.159E-05 | 5.7616E-04 | -2.0034E-04 | 1.563E-05 |
| 7 | 0 | 7.81721E-03 | 2.4084E-03 | -4.8394E-04 | -5.351E-05 | 1.289E-05 |
| 8 | -2.62067569 | 2.21061E-03 | 2.636E-04 | -3.891E-04 | 5.629E-05 | -2E-06 |
| 9 | 0 | -8.70129E-03 | -6.4519E-04 | 4.601E-05 | -2.07E-06 | 7.7E-07 |
| 10 | 0 | -3.11062E-03 | -7.4027E-04 | 1.898E-05 | 7.29E-06 | -7E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.9712 | mm | 0.0742 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
