# Zoom lens, 10 elements, 5 to 15 mm, f/2.8 to 4.2

- lens: US7408583B2/example-1
- source: US7408583B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 15
- f_number: 2.8 to 4.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Camera, Inc. from the patent "Taking lens apparatus". It has 10
elements and 5 aspheric surfaces. The focal length is 5 to 15 mm at f/2.8 to 4.2. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d11 | d18 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5 | 2.8 | not given | 3.233 | 13.31 | 2.856 | 2.371 | 1.190144 |
| 2 | 9.5 | 3.7 | not given | 1.674 | 4.79 | 8.402 | 6.904 | 1.191189 |
| 3 | 15 | 4.2 | not given | 1.2 | 0.7 | 5.98 | 13.89 | 1.194185 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.701 | 0.9 | 1.85 / 40.04 | element 1 |
| 2 | 8.647 | 2.088 | air |  |
| 3 | infinity | 8.5 | 1.84666 / 23.82 |  |
| 4 | infinity | d4 | air |  |
| 5 | -21.782 | 1.1 | 1.522 / 52.2 | element 2, asphere |
| 6 | 11.586 | 0.9 | air | asphere |
| 7 | 14.073 | 1.524 | 1.80518 / 25.43 | element 3 |
| 8 | 358422.94 | d8 | air |  |
| 9 | 43.083 | 2.062 | 1.63854 / 55.62 | element 4 |
| 10 | -9.18 | 0.8 | 1.84666 / 23.82 | element 5 |
| 11 | -16.737 | d11 | air |  |
| 12 | infinity | 0.722 | air | stop |
| 13 | 7.459 | 1.978 | 1.62041 / 60.29 | element 6 |
| 14 | 33.058 | 1.044 | air |  |
| 15 | 11.623 | 3.032 | 1.75 / 25.14 | element 7 |
| 16 | -5.814 | 0.01 | 1.514 / 42.83 | element 8 |
| 17 | -5.814 | 1.357 | 1.84506 / 23.66 | element 9 |
| 18 | 5.068 | d18 | air | asphere |
| 19 | -18.602 | 2.356 | 1.522 / 52.2 | element 10, asphere |
| 20 | -5.401 | 0.6 | air | asphere |
| 21 | infinity | 1.667 | 1.5168 / 64.2 |  |
| 22 | infinity | 0.556 | air |  |
| 23 | infinity | 0.833 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 0.00029414098 | -2.4733506e-05 | 8.7070898e-07 | -1.2827015e-08 |
| 6 | 0 | 0.00020824187 | -2.2777976e-05 | 8.3844415e-07 | -1.2745727e-08 |
| 18 | 0 | 0.00062307152 | 4.2691528e-05 | -3.8772774e-06 |  |
| 19 | 0 | -0.00036121443 | 3.7845288e-05 | -5.4090483e-06 | 3.8670552e-08 |
| 20 | 0 | 0.0014658788 | -7.7179378e-06 | -1.4042061e-06 |  |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.5 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 9.5 | mm | 0.05 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 15 | mm | 0.5 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
