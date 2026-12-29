# Zoom lens, 10 elements, 28.87 to 100.96 mm, f/4.33 to 9.06

- lens: US6028716A/lens-table-7
- source: US6028716A
- example: Lens table 7, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.87 to 100.96
- f_number: 4.33 to 9.06
- half_field_deg: 36.85 to 12.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 3 aspheric
surfaces. The focal length is 28.87 to 100.96 mm at f/4.33 to 9.06, with a half field of 36.85 to
12.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d8 | d11 | d13 | d19 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.87 | 4.33 | 36.85 | 2.6 | 8.13 | 3.11 | 3.14 | 7.9 | 5.16338 |
| 2 | 53.99 | not given | not given | 1.78 | 6 | 5.62 | 5.32 | 2.07 | 27.009918 |
| 3 | 100.96 | 9.06 | 12.1 | 3.17 | 0.99 | 6.81 | 7.05 | 0.99 | 56.638159 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.62 | 2.4 | 1.84665 / 23.8 | element 1 |
| 2 | 2359.07 | d2 | air |  |
| 3 | -47.19 | 1.2 | 1.6779 / 54.9 | element 2 |
| 4 | 20.14 | d4 | air | asphere |
| 5 | 15.03 | 1.8 | 1.80609 / 41 | element 3 |
| 6 | 17.51 | 3.3 | 1.58913 / 61.2 | element 4 |
| 7 | -18.42 | 1 | 1.84665 / 23.8 | element 5 |
| 8 | -37.77 | d8 | air |  |
| 9 | infinity | 2 | air | stop |
| 10 | -19.59 | 1.2 | 1.80518 / 25.4 | element 6, asphere |
| 11 | -103.12 | d11 | air |  |
| 12 | 158.88 | 4.9 | 1.73077 / 40.6 | element 7 |
| 13 | -14.29 | d13 | air | asphere |
| 14 | -74.61 | 1.2 | 1.77249 / 49.6 | element 8 |
| 15 | 48.59 | 2.93 | air |  |
| 16 | 62.86 | 2.5 | 1.69894 / 30.1 | element 9 |
| 17 | 155.09 | 4.03 | air |  |
| 18 | -30.71 | 1.5 | 1.74319 / 49.3 | element 10 |
| 19 | -2469.17 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0.2354 | -1.566E-05 | -5.4231E-08 | -1.294E-10 |
| 10 | 3.68674 | -6.371E-05 | -3.434E-07 | -1.145E-08 |
| 13 | -2.8642 | -9.38E-05 | 2.964E-07 | -8.088E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.87 | mm | 0.115 | printed | lens table of Lens table 7 in text.md |
| f_2 | focal length | position 2 | 53.99 | mm | 0.216 | printed | lens table of Lens table 7 in text.md |
| f_3 | focal length | position 3 | 100.96 | mm | 0.404 | printed | lens table of Lens table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
