# Zoom lens, 18 elements, 8.76 to 127.38 mm, f/2.88 to 4.64

- lens: US10197780B2/lens-table-1
- source: US10197780B2
- example: Lens table 1, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.76 to 127.38
- f_number: 2.88 to 4.64
- half_field_deg: 36.37 to 3.33
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 18 elements and 4 aspheric surfaces. The focal length is 8.76 to 127.38
mm at f/2.88 to 4.64, with a half field of 36.37 to 3.33 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d16 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.76 | 2.88 | 36.37 | 0.72 | 35.84 | 14.36 | 3.14 | 16.45 |
| 2 | 52.08 | 3.74 | 8.1 | 24.55 | 12.01 | 0.7 | 16.56 | 16.69 |
| 3 | 127.38 | 4.64 | 3.33 | 34.76 | 1.8 | 0.7 | 16.26 | 16.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 214.09 | 1.47 | 1.9165 / 31.6 | element 1 |
| 2 | 40.748 | 6.31 | 1.43875 / 94.9 | element 2 |
| 3 | -189.371 | 0.17 | air |  |
| 4 | 92.942 | 1.78 | 1.76385 / 48.5 | element 3 |
| 5 | 196.508 | 0.17 | air |  |
| 6 | 41.556 | 4.6 | 1.76385 / 48.5 | element 4 |
| 7 | 5650.182 | d7 | air |  |
| 8 | -3933.506 | 0.82 | 1.83481 / 42.7 | element 5 |
| 9 | 11.758 | 4.18 | air |  |
| 10 | 1462.054 | 0.62 | 1.58313 / 59.5 | element 6, asphere |
| 11 | 44.234 | 3.4 | air | asphere |
| 12 | -13.983 | 0.62 | 1.437 / 95.1 | element 7 |
| 13 | -156.68 | 0.17 | air |  |
| 14 | 108.152 | 1.81 | 1.92286 / 18.9 | element 8 |
| 15 | -57.051 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 16.081 | 4.41 | 1.58313 / 59.4 | element 9, asphere |
| 18 | -89.455 | 3.06 | air | asphere |
| 19 | 90.014 | 0.63 | 1.834 / 37.2 | element 10 |
| 20 | 17.078 | 1.2 | air |  |
| 21 | 34.311 | 2.64 | 1.437 / 95.1 | element 11 |
| 22 | -48.019 | 0.5 | air |  |
| 23 | 20.461 | 0.68 | 1.95375 / 32.3 | element 12 |
| 24 | 13.96 | 4.01 | 1.53775 / 74.7 | element 13 |
| 25 | -72.479 | d25 | air |  |
| 26 | -56.965 | 1.22 | 2.00069 / 25.5 | element 14 |
| 27 | -22.518 | 0.83 | 1.6968 / 55.5 | element 15 |
| 28 | 20.737 | d28 | air |  |
| 29 | 215.424 | 4.31 | 1.497 / 81.5 | element 16 |
| 30 | -17.616 | 0.75 | 2.00069 / 25.5 | element 17 |
| 31 | -33.477 | 0.17 | air |  |
| 32 | 28.721 | 4.39 | 1.53775 / 74.7 | element 18 |
| 33 | -48.02 | 5.31 | air |  |
| 34 | infinity | 2 | 1.51633 / 64.1 |  |
| 35 | infinity | 7.16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 26781.9 | 8.01158E-05 | -2.29086E-06 | 1.1297E-08 |
| 11 | 16.3872 | 2.03794E-05 | -2.52446E-06 | 1.14776E-08 |
| 17 | -0.236021 | -1.27121E-05 | -1.17494E-08 | -8.03485E-11 |
| 18 | -46.2882 | 6.13863E-06 | -1.72511E-09 | -1.94674E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.76 | mm | 0.035 | printed | lens table of Lens table 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 13.79 | mm | 0.0552 | printed | lens table of Lens table 1 in text.md |
| f_2 | focal length | position 2 | 52.08 | mm | 0.208 | printed | lens table of Lens table 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 13.79 | mm | 0.0552 | printed | lens table of Lens table 1 in text.md |
| f_3 | focal length | position 3 | 127.38 | mm | 0.51 | printed | lens table of Lens table 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 13.79 | mm | 0.0637 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
