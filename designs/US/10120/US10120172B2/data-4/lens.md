# Camera lens, 10 elements, 35.14 mm, f/2.91

- lens: US10120172B2/data-4
- source: US10120172B2
- example: Data 4, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 35.14
- f_number: 2.91
- half_field_deg: 21.24
- wavelength_um: 0.5876
- reading: program
- magnification: 0 to -1

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
including the same". It has 10 elements and 2 aspheric surfaces. The focal length is 35.14 mm at
f/2.91, with a half field of 21.24 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | magnification | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 35.14 | 2.91 | 21.24 | infinity | 0 | 2.85 | 15.75 |
| 2 | not given | not given | not given | 29.3 | -1 | 16.19 | 2.41 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.024 | 3.34 | 1.85478 / 24.8 | element 1 |
| 2 | 215.666 | 0.9 | 1.53775 / 74.7 | element 2 |
| 3 | 9.448 | 8.38 | air |  |
| 4 | -93.499 | 1.81 | 1.7725 / 49.6 | element 3 |
| 5 | -32.555 | 4.15 | air |  |
| 6 | -16.325 | 0.81 | 1.85478 / 24.8 | element 4 |
| 7 | 44.167 | 4.59 | 1.62299 / 58.2 | element 5 |
| 8 | -21.723 | 0.15 | air |  |
| 9 | 65.204 | 4.76 | 1.76802 / 49.2 | element 6, asphere |
| 10 | -17.392 | 0.5 | air | asphere |
| 11 | infinity | d11 | air | stop |
| 12 | -171.676 | 1.37 | 1.95906 / 17.5 | element 7 |
| 13 | -45.565 | 0.5 | 1.7495 / 35.3 | element 8 |
| 14 | 21.599 | 5.87 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | 68.834 | 1 | 1.72916 / 54.7 | element 9 |
| 17 | 30.368 | 7.59 | 1.58913 / 61.1 | element 10 |
| 18 | -35.497 | 34.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | -1.48394E-05 | -2.45021E-08 | -8.0903E-12 |
| 10 | 0 | 1.43684E-05 | -1.0178E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.14 | mm | 0.141 | printed | lens table of Data 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The object distance of position 2 is calculated so that the image stays in its plane. The printed
  magnification follows from it.
