# Zoom lens, 16 elements, 10.19 to 38.73 mm, f/2.88 to 4.86

- lens: US9880376B2/embodiment-4
- source: US9880376B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.19 to 38.73
- f_number: 2.88 to 4.86
- half_field_deg: 39.6 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 16 elements and 3 aspheric surfaces. The focal length is 10.19 to 38.73
mm at f/2.88 to 4.86, with a half field of 39.6 to 11.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d26 | d30 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.19 | 2.88 | 39.6 | 1.5 | 18.41 | 2.85 | 2.83 | 4.33 |
| 2 | 29.64 | 4.35 | 15.5 | 18.66 | 4.78 | 8.27 | 9.4 | 5.96 |
| 3 | 38.73 | 4.86 | 11.7 | 23.15 | 3.24 | 8.82 | 13.96 | 5.12 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.52 | 1.38 | 1.95906 / 17.5 | element 1 |
| 2 | 49.486 | 2.26 | 1.497 / 81.5 | element 2 |
| 3 | 106.201 | 0.17 | air |  |
| 4 | 40.287 | 4.14 | 1.456 / 90.3 | element 3 |
| 5 | -2204.52 | d5 | air |  |
| 6 | -385.783 | 0.72 | 1.95375 / 32.3 | element 4 |
| 7 | 11.428 | 5.05 | air |  |
| 8 | -24.555 | 0.62 | 1.59282 / 68.6 | element 5 |
| 9 | 33.755 | 0.18 | air |  |
| 10 | 24.025 | 2 | 1.95906 / 17.5 | element 6 |
| 11 | 1298.567 | d11 | air |  |
| 12 | infinity | 2.55 | air | stop |
| 13 | 14.471 | 2.28 | 1.883 / 40.8 | element 7, asphere |
| 14 | 168.057 | 2.98 | air | asphere |
| 15 | 25.34 | 0.75 | 1.92286 / 20.9 | element 8 |
| 16 | 11.049 | 0.63 | air |  |
| 17 | 14.154 | 2.21 | 1.56907 / 71.3 | element 9 |
| 18 | -20.386 | 0.28 | air |  |
| 19 | -71.292 | 0.75 | 1.54814 / 45.8 | element 10 |
| 20 | 22.603 | 1 | air |  |
| 21 | 101.998 | 1.47 | 1.741 / 52.6 | element 11, asphere |
| 22 | 83.394 | 1.97 | air |  |
| 23 | 25.039 | 0.75 | 1.72 / 50.2 | element 12 |
| 24 | 13.723 | 1.43 | air |  |
| 25 | 14.865 | 2.3 | 1.59282 / 68.6 | element 13 |
| 26 | -140.605 | d26 | air |  |
| 27 | -51.718 | 0.75 | 1.60323 / 42.5 | element 14 |
| 28 | 30.73 | 0.52 | air |  |
| 29 | 76.99 | 0.98 | 2.001 / 29.1 | element 15 |
| 30 | 239.026 | d30 | air |  |
| 31 | 15.854 | 3.45 | 1.497 / 81.5 | element 16 |
| 32 | 64.949 | d32 | air |  |
| 33 | infinity | 3.8 | 1.51633 / 64.1 |  |
| 34 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -0.449467 | 6.36803E-06 | -9.68889E-08 | -5.42751E-09 |
| 14 | 492.473 | 3.10116E-05 | -3.11498E-07 | -8.48583E-09 |
| 21 | 2.38764 | -3.0033E-05 | 2.04655E-07 | -8.87921E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.19 | mm | 0.0408 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.83 | mm | 0.0313 | printed | lens table of Embodiment 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.6 deg, position 1 | 6.8 | mm | 0.136 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 29.64 | mm | 0.119 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 9.46 | mm | 0.0378 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 38.73 | mm | 0.155 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.63 | mm | 0.0345 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
