# Zoom lens, 13 elements, 36 to 131 mm, f/4.6 to 5.84

- lens: US5272565A/example-3
- source: US5272565A
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 131
- f_number: 4.6 to 5.84
- half_field_deg: 31 to 9.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 13
elements and 2 aspheric surfaces. The focal length is 36 to 131 mm at f/4.6 to 5.84, with a half
field of 31 to 9.38 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d27 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | 4.6 | 31 | 1.5 | 17.75 | 1.5 | 12.013307 |
| 2 | 68.7 | 5.3 | 17.48 | 10.878 | 8.155 | 14.274 | 12.078726 |
| 3 | 131 | 5.84 | 9.38 | 17.391 | 1 | 36.213 | 12.257203 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 247.9253 | 1.8 | 1.80518 / 25.43 | element 1 |
| 2 | 64.8293 | 1.55 | air |  |
| 3 | 279.7489 | 3.7 | 1.60311 / 60.7 | element 2 |
| 4 | -78.2893 | 0.15 | air |  |
| 5 | 29.7043 | 3.2313 | 1.48749 / 70.2 | element 3 |
| 6 | 84.2927 | d6 | air |  |
| 7 | -401.7589 | 1.38 | 1.7725 / 49.66 | element 4 |
| 8 | 21.1263 | 3.2 | air |  |
| 9 | -81.3436 | 1.1 | 1.7725 / 49.66 | element 5 |
| 10 | 130.7502 | 0.15 | air |  |
| 11 | 31.4419 | 3.8 | 1.80518 / 25.43 | element 6 |
| 12 | -49.8123 | 1 | air |  |
| 13 | -30.5394 | 1 | 1.8061 / 40.95 | element 7 |
| 14 | 479.7419 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 23.4154 | 5 | 1.60311 / 60.7 | element 8, asphere |
| 17 | -53.326 | 0.15 | air |  |
| 18 | 40.9594 | 4.4 | 1.48749 / 70.2 | element 9 |
| 19 | -33.4096 | 0.5 | air |  |
| 20 | -30.4882 | 1.1 | 1.84666 / 23.88 | element 10 |
| 21 | -581.3461 | 1 | air |  |
| 22 | infinity | 21 | 1.51633 / 64.15 |  |
| 23 | infinity | 1 | air |  |
| 24 | 44.3813 | 3 | 1.5927 / 35.29 | element 11 |
| 25 | -136.0514 | 4.65 | air |  |
| 26 | -14.2955 | 2 | 1.7725 / 49.66 | element 12, asphere |
| 27 | -171.5013 | d27 | air |  |
| 28 | -143.2098 | 5 | 1.48749 / 70.2 | element 13 |
| 29 | -41.934 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 0 | -8.9919E-06 | -5.5381E-09 | -1.6667E-11 |
| 26 | 0 | -5.425E-06 | 5.8051E-09 | 4.7074E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 68.7 | mm | 0.275 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
