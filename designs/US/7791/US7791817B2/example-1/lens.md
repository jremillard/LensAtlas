# Zoom lens, 9 elements, 5.07 to 17.37 mm, f/3.3 to 5.09

- lens: US7791817B2/example-1
- source: US7791817B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.07 to 17.37
- f_number: 3.3 to 5.09
- half_field_deg: 40.415 to 12.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Electronic image pickup apparatus". It has 9
elements and 5 aspheric surfaces. The focal length is 5.07 to 17.37 mm at f/3.3 to 5.09. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 5.07 | 3.3 | 40.415 | 16.58 | 3.27 | 3.9 |
| 2 | 9.58 | 4.5 | 22 | 8.94 | 2.93 | 11.88 |
| 3 | 17.37 | 5.09 | 12.23 | 1.98 | 16.25 | 5.52 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.208 | 1 | 1.85135 / 40.1 | element 1 |
| 2 | 6.337 | 3.1 | air | asphere |
| 3 | infinity | 7.8 | 1.83481 / 42.71 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | -1172.817 | 0.66 | 1.497 / 81.54 | element 2 |
| 6 | 10.191 | 1.69 | 1.90366 / 31.31 | element 3 |
| 7 | 29.145 | d7 | air |  |
| 8 | infinity | 0.75 | air | stop |
| 9 | 11.445 | 3.16 | 1.59201 / 67.02 | element 4, asphere |
| 10 | -14.097 | 0.1 | air | asphere |
| 11 | 7.662 | 2 | 1.72916 / 54.68 | element 5 |
| 12 | -47.575 | 0.1 | air |  |
| 13 | -291.192 | 1.51 | 1.883 / 40.76 | element 6 |
| 14 | -10.276 | 0.66 | 1.90366 / 31.31 | element 7 |
| 15 | 4.48 | d15 | air |  |
| 16 | 36.574 | 0.7 | 1.804 / 46.57 | element 8 |
| 17 | 14.427 | d17 | air |  |
| 18 | 10.155 | 3.55 | 1.58913 / 61.25 | element 9, asphere |
| 19 | -14.054 | 0.5 | air | asphere |
| 20 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -1.68882E-04 | -4.89187E-06 | -4.47919E-08 | 2.02995E-09 | -1.74477E-10 |
| 9 | 0 | -2.99481E-04 | -1.32415E-05 | 6.1001E-07 | -3.03819E-08 | 0 |
| 10 | 0 | 1.74109E-05 | -6.7133E-06 | 1.81593E-07 | -1.56812E-08 | 0 |
| 18 | 0 | -9.25614E-04 | 7.45283E-05 | -3.13454E-06 | 2.8974E-08 | 0 |
| 19 | 0 | -2.05197E-03 | 2.9236E-04 | -1.69661E-05 | 4.22694E-07 | -4.07295E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.07 | mm | 0.0203 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 9.58 | mm | 0.0383 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 17.37 | mm | 0.0695 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
