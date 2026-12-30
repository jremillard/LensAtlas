# Zoom lens, 5 elements, 8.203 to 23.275 mm, f/3.17 to 5.21

- lens: US7277233B2/example-1
- source: US7277233B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.203 to 23.275
- f_number: 3.17 to 5.21
- half_field_deg: 30.25 to 10.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging system incorporating
it". It has 5 elements and 3 aspheric surfaces. The focal length is 8.203 to 23.275 mm at f/3.17 to
5.21, with a half field of 30.25 to 10.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 8.203 | 3.17 | 30.25 | 21.11 | 9.73 |
| 2 | 13.499 | 3.89 | 18.55 | 9.71 | 13.23 |
| 3 | 23.275 | 5.21 | 10.9 | 2.3 | 19.7 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.042 | 1.2 | 1.76802 / 49.24 | element 1 |
| 2 | 6.708 | 2.1 | air | asphere |
| 3 | 10.793 | 2.02 | 1.90366 / 31.31 | element 2 |
| 4 | 23.068 | d4 | air |  |
| 5 | infinity | -0.85 | air | stop |
| 6 | 6.848 | 2.71 | 1.77377 / 47.18 | element 3, asphere |
| 7 | 108.781 | 0.8 | 1.80518 / 25.43 | element 4 |
| 8 | 7.546 | 4.11 | 1.58313 / 59.46 | element 5 |
| 9 | 29.503 | d9 | air | asphere |
| 10 | infinity | 0.95 | 1.54771 / 62.84 |  |
| 11 | infinity | 0.55 | air |  |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 1.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.294 | -7.55134E-05 | -5.49709E-07 | -4.99503E-08 | 1.19213E-12 | 0 |
| 6 | -0.845 | 3.13655E-04 | 6.27405E-08 | 3.18418E-07 | -5.48797E-09 | 0 |
| 9 | -0.299 | 1.52846E-03 | -6.38153E-06 | 8.63601E-06 | -5.05358E-07 | 2.28142E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.203 | mm | 0.0328 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 13.499 | mm | 0.054 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 23.275 | mm | 0.0931 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
