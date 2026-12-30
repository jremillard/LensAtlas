# Zoom lens, 12 elements, 4.63 to 107 mm, f/3.13 to 7.1

- lens: US9470878B2/embodiment-3
- source: US9470878B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.63 to 107
- f_number: 3.13 to 7.1
- half_field_deg: 33.65 to 2.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus using
the same". It has 12 elements and 4 aspheric surfaces. The focal length is 4.63 to 107 mm at f/3.13
to 7.1, with a half field of 33.65 to 2.03 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 4.63 | 3.13 | 33.65 | 0.89 | 14.64 | 7.04 | 2.87 |
| 2 | 20.9 | 4.24 | 10.51 | 16.12 | 3.69 | 7.35 | 11.69 |
| 3 | 107 | 7.1 | 2.03 | 26.6 | 0.48 | 33.89 | 4.83 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.002 | 0.82 | 1.85478 / 24.8 | element 1 |
| 2 | 29.876 | 3.6 | 1.497 / 81.5 | element 2 |
| 3 | -334.698 | 0.05 | air |  |
| 4 | 26.982 | 2.9 | 1.713 / 53.9 | element 3 |
| 5 | 106.737 | d5 | air |  |
| 6 | -1094.207 | 0.4 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 6.594 | 2.4 | air | asphere |
| 8 | -13 | 0.3 | 1.7725 / 49.6 | element 5 |
| 9 | 13 | 0.17 | air |  |
| 10 | 10.759 | 1.4 | 1.95906 / 17.5 | element 6 |
| 11 | 85.092 | d11 | air |  |
| 12 | infinity | -0.2 | air | stop |
| 13 | 6.278 | 1.6 | 1.6935 / 53.2 | element 7, asphere |
| 14 | -44.532 | 0.05 | air | asphere |
| 15 | 5.782 | 1.4 | 1.60311 / 60.6 | element 8 |
| 16 | 30.003 | 0.3 | 2.001 / 29.1 | element 9 |
| 17 | 4.3 | 0.5 | air |  |
| 18 | 24.279 | 1 | 1.883 / 40.8 | element 10 |
| 19 | -1641.733 | d19 | air |  |
| 20 | 14.915 | 2.8 | 1.7725 / 49.6 | element 11 |
| 21 | -23.489 | 0.4 | 1.92286 / 18.9 | element 12 |
| 22 | -74.7 | d22 | air |  |
| 23 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 24 | infinity | 0.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -13970.5 | 0 | -2.50476E-06 | 2.02767E-07 | -3.64046E-09 |
| 7 | 0.126654 | -3.53172E-05 | 1.92356E-05 | -1.37625E-06 | 6.70369E-08 |
| 13 | -0.351671 | -2.41334E-04 | 5.98944E-06 | -1.19893E-06 | 1.9939E-08 |
| 14 | 4.98579 | 4.10472E-05 | 1.69715E-06 | -6.96534E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 20.9 | mm | 0.0836 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 107 | mm | 0.5 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.3 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 13.12 | mm | 0.05248 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.26 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Corrected: d19 at position 3.** The patent prints 39.89. It is 33.89: only so the spaces add up
  to the printed length of 87.13 and the focal length is 107.
