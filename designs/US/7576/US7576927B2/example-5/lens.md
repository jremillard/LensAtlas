# Zoom lens, 8 elements, 6.62 to 31.88 mm, f/4.1 to 6.29

- lens: US7576927B2/example-5
- source: US7576927B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.62 to 31.88
- f_number: 4.1 to 6.29
- half_field_deg: 31.545 to 7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and electronic imaging apparatus
incorporating the same". It has 8 elements and 5 aspheric surfaces. The focal length is 6.62 to
31.88 mm at f/4.1 to 6.29. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d6 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 6.62 | 4.1 | 31.545 | 1.04 | 15.8 | 3.92 | 3.74 |
| 2 | 14.31 | 5.26 | 14.7 | 6.24 | 8.01 | 7.88 | 5.46 |
| 3 | 31.88 | 6.29 | 7 | 12 | 1.36 | 12.77 | 8.79 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.89 | 3.07 | 1.497 / 81.54 | element 1, asphere |
| 2 | -32.954 | d2 | air | asphere |
| 3 | -12.063 | 0.68 | 1.8061 / 40.92 | element 2, asphere |
| 4 | 7.786 | 1.27 | air | asphere |
| 5 | 11.814 | 1.84 | 1.92286 / 18.9 | element 3 |
| 6 | 31.303 | d6 | air |  |
| 7 | infinity | -0.2 | air | stop |
| 8 | 6.546 | 1.32 | 1.6935 / 53.21 | element 4, asphere |
| 9 | -46.365 | 0.66 | air |  |
| 10 | 5.092 | 1.95 | 1.51965 / 52.81 | element 5 |
| 11 | 25.457 | 0.01 | 1.56384 / 60.67 | element 6 |
| 12 | 25.457 | 0.5 | 1.84666 / 23.78 | element 7 |
| 13 | 3.437 | d13 | air |  |
| 14 | 12.463 | 2.47 | 1.64663 / 41.07 | element 8 |
| 15 | -63.925 | d15 | air |  |
| 16 | infinity | 0.81 | 1.54771 / 62.84 |  |
| 17 | infinity | 0.57 | air |  |
| 18 | infinity | 0.47 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 6.836 | 8.15281E-06 | -1.47223E-06 | 2.05529E-08 | 1.31207E-10 |
| 2 | -22.648 | -3.68065E-06 | -1.28031E-06 | 3.96618E-08 | 1.95331E-09 |
| 3 | -9.348 | 4.19891E-04 | -1.19422E-05 | 1.64306E-08 | 1.95331E-09 |
| 4 | -0.172 | 5.74177E-04 | 7.70995E-06 | -1.11839E-06 | 1.27634E-08 |
| 8 | -0.195 | -4.52234E-04 | 7.3248E-05 | -1.55941E-05 | 1.19063E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.62 | mm | 0.0265 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 14.31 | mm | 0.0572 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 31.88 | mm | 0.128 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
