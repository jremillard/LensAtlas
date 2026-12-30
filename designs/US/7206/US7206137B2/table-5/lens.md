# Zoom lens, 17 elements, 6 to 105 mm, f/2.88 to 4.6

- lens: US7206137B2/table-5
- source: US7206137B2
- example: Table 5, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 105
- f_number: 2.88 to 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Photo Imaging, Inc. from the patent "Taking optical system and image
sensing apparatus". It has 17 elements and 6 aspheric surfaces. The focal length is 6 to 105 mm at
f/2.88 to 4.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d21 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 6 | 2.88 | not given | 1 | 47.42 | 3.51 | 3.67 |
| 2 | 25.1 | 4 | not given | 18.02 | 17.76 | 13.52 | 6.29 |
| 3 | 105 | 4.6 | not given | 32.04 | 1.32 | 18.07 | 4.16 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.264 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 35.19 | 0.01 | 1.514 / 42.83 | element 2 |
| 3 | 35.19 | 5.79 | 1.497 / 81.61 | element 3 |
| 4 | -919.485 | 0.1 | air |  |
| 5 | 33.618 | 3.51 | 1.668292 / 58.46 | element 4 |
| 6 | 76.757 | d6 | air |  |
| 7 | 76.34 | 1.1 | 1.8061 / 33.27 | element 5, asphere |
| 8 | 8.868 | 6.77 | air |  |
| 9 | -16.08 | 1 | 1.497 / 81.61 | element 6 |
| 10 | 15.767 | 0.01 | 1.514 / 42.83 | element 7 |
| 11 | 15.767 | 3.24 | 1.84666 / 23.78 | element 8 |
| 12 | 378.217 | d12 | air |  |
| 13 | infinity | 1.8 | air | stop |
| 14 | 9.091 | 6.64 | 1.58913 / 61.24 | element 9, asphere |
| 15 | -26.364 | 0.01 | 1.514 / 42.83 | element 10 |
| 16 | -26.364 | 2.4 | 1.834224 / 42.58 | element 11 |
| 17 | 9.829 | 1 | air |  |
| 18 | 9.939 | 2.5 | 1.497 / 81.61 | element 12 |
| 19 | -19.027 | 3.52 | air |  |
| 20 | 76.839 | 2.47 | 1.53048 / 55.72 | element 13, asphere |
| 21 | 22.045 | d21 | air | asphere |
| 22 | 33.597 | 2.73 | 1.48749 / 70.45 | element 14 |
| 23 | -13.067 | 0.01 | 1.514 / 42.83 | element 15 |
| 24 | -13.067 | 0.8 | 1.765027 / 26.89 | element 16 |
| 25 | -21.635 | d25 | air |  |
| 26 | -17.903 | 1.5 | 1.53048 / 55.72 | element 17, asphere |
| 27 | -26.647 | 1 | air | asphere |
| 28 | infinity | 3.5 | 1.51633 / 64.14 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | 2.49041E-05 | 8.13758E-08 | -4.49554E-09 | 4.7361E-11 | -1.67504E-13 |
| 14 | 0 | -6.65843E-05 | 2.51873E-07 | -5.29869E-08 | 1.29513E-09 | -1.31597E-11 |
| 20 | 0 | -1.20828E-03 | -9.85746E-06 | 3.88854E-07 | -1.66592E-08 | 0 |
| 21 | 0 | -1.09887E-03 | 7.22544E-06 | -6.77749E-08 | 0 | 0 |
| 26 | 0 | -3.50821E-04 | -1.50755E-05 | 0 | 0 | 0 |
| 27 | 0 | -6.98374E-04 | -1.05709E-05 | -2.24731E-07 | 1.06287E-08 | 4.53933E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.051 | printed | lens table of Table 5 in text.md |
| f_2 | focal length | position 2 | 25.1 | mm | 0.1 | printed | lens table of Table 5 in text.md |
| f_3 | focal length | position 3 | 105 | mm | 0.42 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: no angle or image height is printed.
- d6, d12, d21, d25: the table prints three values joined by "~", for the three positions.
