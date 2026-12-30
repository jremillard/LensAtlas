# Zoom lens, 6 elements, 5.15 to 14.935 mm, f/2.87 to 4.87

- lens: US5808810A/example-3
- source: US5808810A
- example: Example 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 14.935
- f_number: 2.87 to 4.87
- half_field_deg: 31.45 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact rear focusing zoom lens system".
It has 6 elements and 3 aspheric surfaces. The focal length is 5.15 to 14.935 mm at f/2.87 to 4.87,
with a half field of 31.45 to 11.9 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d7 | d13 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 2.87 | 31.45 | 1.95 | 8.704 | 7.82 | 1.2 | 4.364349 |
| 2 | 8.77 | 3.34 | 19.75 | 7.698 | 2.956 | 5.531 | 3.49 | 4.363796 |
| 3 | 14.935 | 4.87 | 11.9 | 9.454 | 1.2 | 1.2 | 7.82 | 4.364681 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.0217 | 2.2 | 1.48749 / 70.21 | element 1 |
| 2 | -156.1195 | d2 | air |  |
| 3 | -89.3465 | 0.8 | 1.60311 / 60.7 | element 2 |
| 4 | 4.1868 | 1.85 | air |  |
| 5 | 39.7462 | 2.3 | 1.80518 / 25.43 | element 3 |
| 6 | -63.5644 | d6 | air | asphere |
| 7 | infinity | d7 | air | stop |
| 8 | 5.9306 | 3.4 | 1.58913 / 61.18 | element 4, asphere |
| 9 | -112.8018 | 0.15 | air |  |
| 10 | 18.5867 | 0.8 | 1.84666 / 23.78 | element 5 |
| 11 | 6.3746 | 1 | air |  |
| 12 | 19.2246 | 2.3 | 1.713 / 53.84 | element 6, asphere |
| 13 | -14.3982 | d13 | air |  |
| 14 | infinity | 3.2222 | 1.51633 / 64.15 |  |
| 15 | infinity | 1.7778 | 1.617 / 62.79 |  |
| 16 | infinity | 1.1111 | air |  |
| 17 | infinity | 0.8333 | 1.51633 / 64.15 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -6.3564E-04 | -1.9176E-05 | -1.0436E-06 | 7.1398E-08 | -5.1862E-09 |
| 8 | 0 | -4.547E-04 | -8.2785E-06 | -6.2444E-07 | 7.6006E-08 | -2.628E-09 |
| 12 | 0 | -2.5873E-04 | -1.7026E-05 | 2.2742E-06 | -1.9309E-07 | 3.2543E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 8.77 | mm | 0.0351 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 14.935 | mm | 0.0597 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
