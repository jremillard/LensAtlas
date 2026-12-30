# Zoom lens, 11 elements, 4.63 to 78.97 mm, f/3.92 to 7.1

- lens: US9470878B2/embodiment-1
- source: US9470878B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.63 to 78.97
- f_number: 3.92 to 7.1
- half_field_deg: 35.4 to 2.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus using
the same". It has 11 elements and 4 aspheric surfaces. The focal length is 4.63 to 78.97 mm at
f/3.92 to 7.1, with a half field of 35.4 to 2.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.025 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 4.63 | 3.92 | 35.4 | 0.47 | 16.24 | 7.71 | 2.01 |
| 2 | 20.58 | 5.39 | 10.66 | 13.16 | 4.22 | 7.69 | 9.89 |
| 3 | 78.97 | 7.1 | 2.75 | 22.04 | 0.5 | 20.86 | 2.57 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.571 | 0.82 | 2.001 / 29.1 | element 1 |
| 2 | 21.791 | 3.5 | 1.497 / 81.5 | element 2 |
| 3 | 409.083 | 0.05 | air |  |
| 4 | 22.576 | 2.9 | 1.713 / 53.9 | element 3 |
| 5 | 153.948 | d5 | air |  |
| 6 | 269.023 | 0.4 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 6.049 | 2.8 | air | asphere |
| 8 | -16.326 | 0.3 | 1.83481 / 42.7 | element 5 |
| 9 | 16.326 | 0.17 | air |  |
| 10 | 11.471 | 1.4 | 1.95906 / 17.5 | element 6 |
| 11 | 126.251 | d11 | air |  |
| 12 | infinity | -0.2 | air | stop |
| 13 | 7.247 | 1.6 | 1.8061 / 40.7 | element 7, asphere |
| 14 | -18.505 | 0.05 | air | asphere |
| 15 | 5.027 | 1.4 | 1.59282 / 68.6 | element 8 |
| 16 | 32.322 | 0.3 | 2.00069 / 25.5 | element 9 |
| 17 | 3.749 | d17 | air |  |
| 18 | 11.933 | 2.35 | 1.63854 / 55.4 | element 10 |
| 19 | -46.451 | 0.4 | 1.92286 / 18.9 | element 11 |
| 20 | -125.623 | d20 | air |  |
| 21 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 22 | infinity | 0.94 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -4987.96 | -3.44592E-05 | 8.9722E-06 | -1.74458E-07 | 8.04728E-10 |
| 7 | 0.333333 | -2.50036E-04 | 3.67516E-05 | -1.8499E-06 | 8.76148E-08 |
| 13 | 1.20904 | -1.42435E-03 | -2.45519E-05 | -6.59501E-06 | -9.74137E-07 |
| 14 | 24.8242 | -2.09231E-04 | 3.82963E-05 | -1.48471E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.48 | mm | 0.0139 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 20.58 | mm | 0.0823 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.36 | mm | 0.0454 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 78.97 | mm | 0.316 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.04 | mm | 0.0395 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
