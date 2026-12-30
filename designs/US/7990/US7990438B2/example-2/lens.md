# Zoom lens, 7 elements, 6.55 to 31.34 mm, f/3.25 to 5.05

- lens: US7990438B2/example-2
- source: US7990438B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.55 to 31.34
- f_number: 3.25 to 5.05
- half_field_deg: 34.555 to 6.465
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Imaging apparatus adapted to implement
electrical image restoration processing". It has 7 elements and 8 aspheric surfaces. The focal
length is 6.55 to 31.34 mm at f/3.25 to 5.05, with a half field of 34.555 to 6.465 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d6 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 6.55 | 3.25 | 34.555 | 0.98 | 8.5 | 2.77 | 4.14 |
| 2 | 14.29 | 3.82 | 14.43 | 6.17 | 3.55 | 3.54 | 6.03 |
| 3 | 31.34 | 5.05 | 6.465 | 10.16 | 1 | 13.19 | 3.69 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.576 | 3.1 | 1.497 / 81.54 | element 1, asphere |
| 2 | -34.901 | d2 | air | asphere |
| 3 | -12.242 | 0.8 | 1.8061 / 40.92 | element 2, asphere |
| 4 | 5.092 | 1 | air | asphere |
| 5 | 7.035 | 1.76 | 1.92286 / 20.88 | element 3 |
| 6 | 13.136 | d6 | air |  |
| 7 | infinity | 0.06 | air | stop |
| 8 | 7.206 | 1.8 | 1.7725 / 49.6 | element 4, asphere |
| 9 | -16.361 | 0.1 | air | asphere |
| 10 | 7.946 | 1.6 | 1.72916 / 54.68 | element 5 |
| 11 | 72.753 | 0.7 | 1.84666 / 23.78 | element 6 |
| 12 | 3.957 | d12 | air |  |
| 13 | 9.054 | 1.8 | 1.69895 / 30.13 | element 7, asphere |
| 14 | 60.902 | d14 | air | asphere |
| 15 | infinity | 0.81 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.57 | air |  |
| 17 | infinity | 0.47 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.04557E-05 | 4.78766E-08 | -3.29005E-09 | 7.61743E-11 |
| 2 | 0 | 1.02541E-04 | -6.32316E-07 | 4.94778E-09 | -4.47738E-12 |
| 3 | 0 | 4.38031E-04 | 6.87497E-06 | -5.54821E-07 | 1.06885E-08 |
| 4 | 0 | -2.46251E-04 | 1.68652E-05 | -1.46504E-06 | -2.60311E-09 |
| 8 | 0.519 | -1.40739E-03 | -5.08831E-05 | -9.03189E-07 | -1.12315E-06 |
| 9 | 0 | -7.27152E-04 | -4.73951E-05 | -7.52743E-07 | -8.73382E-07 |
| 13 | 0 | 5.21208E-04 | -8.23673E-06 | 0 | 0 |
| 14 | 0 | 1.01251E-03 | -1.72933E-05 | 8.01285E-08 | -3.51319E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.55 | mm | 0.0262 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 14.29 | mm | 0.0572 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 31.34 | mm | 0.125 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
