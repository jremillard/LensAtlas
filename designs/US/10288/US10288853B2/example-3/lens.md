# Zoom lens, 13 elements, 5.24 to 14.97 mm, f/1.87 to 2.88

- lens: US10288853B2/example-3
- source: US10288853B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.24 to 14.97
- f_number: 1.87 to 2.88
- half_field_deg: 42 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by KONICA MINOLTA, INC. from the patent "Zoom lens and image pickup device". It has 13
elements and 7 aspheric surfaces. The focal length is 5.24 to 14.97 mm at f/1.87 to 2.88, with a
half field of 42 to 17.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d11 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.24 | 1.87 | 42 | 1.29 | 10.284 | 7.718 | 2.834 | 3.22 |
| 2 | 9 | 2.18 | 27.7 | 7.506 | 4.068 | 5.23 | 3.465 | 5.074 |
| 3 | 14.97 | 2.88 | 17.5 | 9.574 | 2 | 0.5 | 4.677 | 8.592 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.306 | 0.9 | 1.80518 / 25.4 | element 1 |
| 2 | 16.259 | 0.01 | 1.5141 / 42.6 | element 2 |
| 3 | 16.259 | 3.837 | 1.7725 / 49.6 | element 3 |
| 4 | 38.476 | d4 | air |  |
| 5 | 1000.017 | 0.833 | 1.7725 / 49.4 | element 4, asphere |
| 6 | 6.619 | 5.17 | air | asphere |
| 7 | -7.102 | 0.6 | 1.64831 / 33.7 | element 5 |
| 8 | -12.061 | 0.1 | air |  |
| 9 | 2053.875 | 1.521 | 1.94595 / 18 | element 6 |
| 10 | -28.676 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 12.322 | 1.689 | 1.80139 / 45.4 | element 7, asphere |
| 13 | 103.848 | 0.468 | air | asphere |
| 14 | 13.752 | 0.8 | 1.68893 / 31.1 | element 8, asphere |
| 15 | 7.575 | 0.01 | 1.5141 / 42.6 | element 9 |
| 16 | 7.575 | 3.766 | 1.497 / 81.6 | element 10 |
| 17 | -9.762 | 0.15 | air |  |
| 18 | 17.657 | 0.6 | 1.7552 / 27.5 | element 11 |
| 19 | 6.634 | d19 | air |  |
| 20 | 23.696 | 1.44 | 1.497 / 81.6 | element 12 |
| 21 | -40.005 | d21 | air |  |
| 22 | 117.891 | 2 | 1.53048 / 55.7 | element 13, asphere |
| 23 | infinity | 1.5 | air | asphere |
| 24 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 25 | infinity | 0.5 | air |  |
| 26 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -1.7935E-04 | 1.2316E-05 | -2.6493E-07 | 2.9737E-09 | -1.2695E-11 |
| 6 | -2.2327 | 3.9646E-04 | 2.0318E-06 | 5.1209E-07 | -1.9299E-08 | 3.1064E-10 |
| 12 | 0.09123 | 4.1195E-05 | 1.5309E-05 | 4.5009E-07 | -3.5413E-08 | 2.7102E-10 |
| 13 | -187.92 | 4.4804E-04 | 5.0434E-05 | -6.7498E-07 | -1.5747E-08 | -1.6892E-10 |
| 14 | -2.3777 | 9.8001E-05 | 4.1911E-05 | -2.0121E-06 | 4.2749E-08 | -4.0585E-10 |
| 22 | 0 | 2.0959E-04 | -3.7518E-05 | -1.3079E-07 | 5.5583E-08 | -2.0007E-09 |
| 23 | 0 | 5.2769E-04 | -8.0842E-05 | 1.3756E-06 | -1.9456E-09 | -4.5391E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.24 | mm | 0.021 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 9 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 14.97 | mm | 0.0599 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The stop was added in the second check from the text of the patent. The table marks it (S).
- The half fields come from the line "W" of the zoom table; the program had not read it.
