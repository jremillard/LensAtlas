# Zoom lens, 13 elements, 3.77 mm, f/1.65

- lens: US10678031B2/lens-table-6
- source: US10678031B2
- example: Lens table 6, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.77
- f_number: 1.65
- half_field_deg: 40.31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus including
the zoom lens, and image pickup system including the zoom lens". It has 13 elements and 5 aspheric
surfaces. The focal length is 3.77 mm at f/1.65, with a half field of 40.31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.31 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.351 | 2 | 1.85478 / 24.8 | element 1 |
| 2 | 43.541 | 8.92 | 1.62299 / 58.2 | element 2, asphere |
| 3 | 1332.553 | 0.15 | air |  |
| 4 | 43.706 | 3.93 | 1.60311 / 60.6 | element 3 |
| 5 | 103.689 | 0.6 | air |  |
| 6 | 85.46 | 0.9 | 1.91082 / 35.3 | element 4 |
| 7 | 9.503 | 4.33 | air |  |
| 8 | 78.594 | 0.6 | 1.76385 / 48.5 | element 5 |
| 9 | 20.075 | 2.88 | air |  |
| 10 | -25.065 | 0.6 | 1.60311 / 60.6 | element 6 |
| 11 | 42.578 | 0.1 | air |  |
| 12 | 24.418 | 2.19 | 1.95906 / 17.5 | element 7 |
| 13 | -317.091 | 50.78 | air |  |
| 14 | infinity | 9.35 | air | stop |
| 15 | 10.776 | 5.85 | 1.497 / 81.5 | element 8, asphere |
| 16 | -53.713 | 4.92 | air | asphere |
| 17 | 37.985 | 2.2 | 1.437 / 95.1 | element 9 |
| 18 | -24.436 | 0.6 | 1.95375 / 32.3 | element 10 |
| 19 | 19.813 | 2.56 | air |  |
| 20 | 8.232 | 2.81 | 1.497 / 81.5 | element 11, asphere |
| 21 | -28.478 | 4.32 | air | asphere |
| 22 | -45.764 | 0.4 | 1.8515 / 40.8 | element 12 |
| 23 | 8.849 | 2.09 | air |  |
| 24 | 16.665 | 2.16 | 1.91082 / 35.3 | element 13 |
| 25 | -22.683 | 2.48 | air |  |
| 26 | infinity | 1.75 | 1.51633 / 64.1 |  |
| 27 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 2 | 0 | -7.65163E-05 | 2.62734E-08 | -2.37848E-11 | 1.48193E-14 | 0 |
| 15 | -1.32628 | 0 | 7.80039E-05 | 1.42926E-07 | -8.50572E-11 | 1.30037E-11 |
| 16 | 0 | 0 | 2.04044E-05 | 8.58515E-08 | 0 | 0 |
| 20 | 0 | 0 | -1.95337E-04 | -1.56355E-06 | 5.75894E-08 | -1.48501E-09 |
| 21 | 0 | 0 | 2.34513E-04 | 7.89634E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.77 | mm | 0.0151 | printed | lens table of Lens table 6 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.14 | mm | 0.0166 | printed | lens table of Lens table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 13, 14, 21, 23 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.
