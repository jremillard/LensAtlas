# Zoom lens, 10 elements, 5.01 to 24.04 mm, f/1.84 to 2.99

- lens: US8928993B2/example-6
- source: US8928993B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.01 to 24.04
- f_number: 1.84 to 2.99
- half_field_deg: 38.52 to 9.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 10 elements and 4 aspheric surfaces. The focal length is 5.01 to 24.04 mm at f/1.84 to
2.99, with a half field of 38.52 to 9.18 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d8 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.01 | 1.84 | 38.515 | 0.3 | 20.88 | 3.94 | 2.86 |
| 2 | 10.97 | 2.25 | 19.885 | 6 | 7.38 | 5.59 | 5.86 |
| 3 | 24.04 | 2.99 | 9.18 | 13.97 | 1.55 | 12.72 | 7.42 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.393 | 2.45 | 1.497 / 81.54 | element 1 |
| 2 | -260.106 | d2 | air |  |
| 3 | 171.127 | 0.7 | 1.883 / 40.76 | element 2 |
| 4 | 7.982 | 4.2 | air |  |
| 5 | -23.38 | 0.6 | 1.883 / 40.76 | element 3 |
| 6 | 53.25 | 0.2 | air |  |
| 7 | 21.441 | 1.6 | 1.92286 / 18.9 | element 4 |
| 8 | -120.476 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 8.12 | 1.98 | 1.7432 / 49.34 | element 5, asphere |
| 11 | -84.847 | 0.1 | air | asphere |
| 12 | 7.946 | 1.82 | 1.83552 / 42.11 | element 6 |
| 13 | -57.655 | 0.4 | 1.7857 / 25.12 | element 7 |
| 14 | 4.5 | 2.14 | air |  |
| 15 | -72.226 | 0.4 | 1.52923 / 58.47 | element 8 |
| 16 | 11.144 | 1.66 | 1.497 / 81.54 | element 9 |
| 17 | -44.832 | d17 | air | asphere |
| 18 | 9.721 | 1.9 | 1.52542 / 55.78 | element 10, asphere |
| 19 | 70 | d19 | air |  |
| 20 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -2.15147E-04 | -1.00465E-06 | -6.50613E-08 |
| 11 | 0 | 2.98737E-05 | 2.46489E-07 | -2.74588E-08 |
| 17 | 0 | -4.17923E-07 | 7.01812E-06 | -7.78124E-07 |
| 18 | 0 | -7.09682E-05 | 3.90578E-07 | -1.0917E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.01 | mm | 0.02 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 10.97 | mm | 0.0439 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 24.04 | mm | 0.0962 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
