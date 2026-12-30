# Zoom lens, 13 elements, 9.06 to 42.7 mm, f/1.85 to 2.88

- lens: US10969564B2/lens-table-3
- source: US10969564B2
- example: Lens table 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.06 to 42.7
- f_number: 1.85 to 2.88
- half_field_deg: 35.52 to 10.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
13 elements and 7 aspheric surfaces. The focal length is 9.06 to 42.7 mm at f/1.85 to 2.88, with a
half field of 35.52 to 10.47 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d11 | d12 | d18 | d20 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.06 | 1.85 | 35.52 | 0.38 | 13.11 | 4.88 | 5.45 | 4.39 | 2.72 | 2.88 |
| 2 | 19 | 2.54 | 21.73 | 7.08 | 3.52 | 3.76 | 3.48 | 8.29 | 2.49 | 7.14 |
| 3 | 42.7 | 2.88 | 10.47 | 17.14 | 0.45 | 0.55 | 1 | 14.61 | 5.31 | 6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.208 | 0.94 | 1.95906 / 17.5 | element 1 |
| 2 | 22.715 | 3.8 | 1.883 / 40.8 | element 2 |
| 3 | 192.857 | d3 | air |  |
| 4 | 245.905 | 0.8 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 11.533 | 3.4 | air | asphere |
| 6 | -68.365 | 1 | 1.92286 / 18.9 | element 4, asphere |
| 7 | -31.499 | 0.94 | air |  |
| 8 | -15.186 | 0.49 | 1.804 / 46.6 | element 5 |
| 9 | 39.856 | 0.1 | air |  |
| 10 | 29.223 | 1.33 | 1.94595 / 18 | element 6 |
| 11 | -1104.115 | d11 | air |  |
| 12 | infinity | d12 | air |  |
| 13 | 16.899 | 2.67 | 1.76802 / 49.2 | element 7, asphere |
| 14 | -54.781 | 0.1 | air | asphere |
| 15 | 10.406 | 2.28 | 1.60311 / 60.6 | element 8 |
| 16 | 32.635 | 0.45 | 1.85478 / 24.8 | element 9 |
| 17 | 9.102 | 3.18 | air |  |
| 18 | infinity | d18 | air |  |
| 19 | 21.136 | 2.95 | 1.497 / 81.5 | element 10 |
| 20 | -43.045 | d20 | air |  |
| 21 | 34.989 | 1.58 | 1.76802 / 49.2 | element 11, asphere |
| 22 | 286.445 | d22 | air |  |
| 23 | -23.907 | 0.53 | 1.76182 / 26.5 | element 12 |
| 24 | 44.669 | 0.05 | air |  |
| 25 | 18.603 | 2.15 | 1.85135 / 40.1 | element 13, asphere |
| 26 | 77.395 | d26 | air |  |
| 27 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 6.73021E-05 | -6.32712E-07 | 5.37667E-09 | -1.81487E-11 | 0 |
| 5 | -5.09661 | 4.72341E-04 | -3.82321E-06 | 4.93153E-08 | -2.74191E-10 | 2.82116E-12 |
| 6 | 0 | 1.51821E-05 | -7.27323E-07 | 0 | 0 | 0 |
| 13 | 0 | -2.35365E-05 | 4.97735E-07 | -1.19326E-08 | 2.23624E-10 | -1.70892E-12 |
| 14 | 0 | 3.1817E-05 | 1.82901E-07 | -6.56881E-10 | 0 | 0 |
| 21 | 0 | -7.47329E-06 | -5.74378E-09 | -1.42226E-09 | 1.62652E-11 | 0 |
| 25 | 0 | -2.83957E-05 | -4.7338E-07 | 3.65458E-10 | -2.01983E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.06 | mm | 0.0362 | printed | lens table of Lens table 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.67 | mm | 0.0187 | printed | lens table of Lens table 3 in text.md |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | lens table of Lens table 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 8.93 | mm | 0.0357 | printed | lens table of Lens table 3 in text.md |
| f_3 | focal length | position 3 | 42.7 | mm | 0.171 | printed | lens table of Lens table 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.79 | mm | 0.0312 | printed | lens table of Lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
