# Zoom lens, 13 elements, 4.7 to 79.93 mm, f/1.7 to 2.66

- lens: US9069155B2/example-8
- source: US9069155B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.7 to 79.93
- f_number: 1.7 to 2.66
- half_field_deg: 33.45 to 2.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM CORPORATION from the patent "Zoom lens and image pickup apparatus". It has
13 elements and 3 aspheric surfaces. The focal length is 4.7 to 79.93 mm at f/1.7 to 2.66, with a
half field of 33.45 to 2.15 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d19 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 4.7 | 1.7 | 33.45 | 0.85 | 25.69 | 8.23 | 7.74 |
| 2 | 79.93 | 2.66 | 2.15 | 25.18 | 1.36 | 10.56 | 5.42 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.4897 | 1.4 | 1.92286 / 20.9 | element 1 |
| 2 | 32.548 | 5.01 | 1.497 / 81.5 | element 2 |
| 3 | 135.7237 | 0.1 | air |  |
| 4 | 39.3757 | 3.5 | 1.62299 / 58.2 | element 3 |
| 5 | 125.4396 | 0.1 | air |  |
| 6 | 28.7292 | 3.3 | 1.713 / 53.9 | element 4 |
| 7 | 68.1394 | d7 | air |  |
| 8 | 55.0733 | 0.7 | 1.90366 / 31.3 | element 5 |
| 9 | 5.6493 | 3.25 | air |  |
| 10 | -22.6969 | 0.71 | 1.883 / 40.8 | element 6 |
| 11 | 12.4053 | 2.8 | 1.92286 / 18.9 | element 7 |
| 12 | -29.7524 | 0.1 | air |  |
| 13 | 25 | 0.9 | 1.50957 / 56.4 | element 8, asphere |
| 14 | 20 | d14 | air | asphere |
| 15 | infinity | 1.4 | air | stop |
| 16 | 10.1643 | 3.2 | 1.80348 / 40.5 | element 9 |
| 17 | 63.9323 | 0.1 | air | asphere |
| 18 | 10.2 | 0.64 | 1.94595 / 18 | element 10 |
| 19 | 7.15 | d19 | air |  |
| 20 | 20.0335 | 3.2 | 1.48749 / 70.2 | element 11 |
| 21 | -10.4871 | 0.2 | air |  |
| 22 | -9.369 | 0.68 | 1.84666 / 23.8 | element 12 |
| 23 | -23.449 | 0.16 | air |  |
| 24 | -68.8004 | 1.95 | 1.713 / 53.9 | element 13 |
| 25 | -14.3006 | d25 | air |  |
| 26 | infinity | 1.61 | 1.5168 / 64.2 |  |
| 27 | infinity | 1.36 | air |  |
| 28 | infinity | 0.32 | 1.5168 / 64.2 |  |
| 29 | infinity | 1.83 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 13 | 0.195274 | -2.8762923E-03 | 3.7600439E-04 | 3.1505834E-05 | 2.0429052E-07 | -1.079574E-06 | -3.3276843E-07 | -1.6978683E-08 |
| 14 | 0.16158 | -3.0498151E-03 | 2.0345542E-04 | 1.4388915E-05 | -2.4200859E-06 | -1.0467859E-06 | -2.6276862E-07 | -2.9600901E-08 |
| 17 | 0.024165 | 1.3934992E-04 | 3.2634233E-05 | 1.8815609E-05 | 4.0928146E-07 | -5.6630787E-07 | -5.8924489E-08 | 3.339226E-08 |

| surface | A10 |
|---|---|
| 13 | 2.4854246E-08 |
| 14 | 2.4600012E-08 |
| 17 | -2.7671859E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 79.93 | mm | 0.32 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
