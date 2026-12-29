# Zoom lens, 6 elements, 28.83 to 102.38 mm, f/3.71 to 10

- lens: US6028716A/lens-table-2
- source: US6028716A
- example: Lens table 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.83 to 102.38
- f_number: 3.71 to 10
- half_field_deg: 36.9 to 11.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 6 elements and 3 aspheric
surfaces. The focal length is 28.83 to 102.38 mm at f/3.71 to 10, with a half field of 36.9 to 11.95
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d6 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.83 | 3.71 | 36.9 | 1.49 | 8.73 | 3.06 | 2.85 | 17.12 | 6.348583 |
| 2 | 54.33 | not given | not given | 1.64 | 14.26 | 7.24 | 5.91 | 5.44 | 36.952461 |
| 3 | 102.38 | 10 | 11.95 | 3.36 | 0.86 | 8.88 | 10.58 | 4.31 | 65.426093 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 519.61 | 1.6 | 1.80518 / 25.4 | element 1 |
| 2 | -351.51 | d2 | air |  |
| 3 | -112.82 | 1.3 | 1.49699 / 81.6 | element 2 |
| 4 | 28.78 | d4 | air |  |
| 5 | 13.78 | 2.5 | 1.49699 / 81.6 | element 3 |
| 6 | 2684.81 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | -35.81 | 2.8 | 1.84665 / 23.8 | element 4, asphere |
| 9 | 1454.82 | d9 | air |  |
| 10 | -317.5 | 4.5 | 1.77249 / 49.6 | element 5 |
| 11 | -16.39 | d11 | air | asphere |
| 12 | -15.81 | 1.8 | 1.63999 / 60.1 | element 6, asphere |
| 13 | -425.93 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | -22.82 | -1.474E-04 | 1.145E-08 | -5.666E-09 |
| 11 | -0.02726 | 6.307E-06 | 3.236E-08 | -5.515E-11 |
| 12 | -0.1579 | 1.052E-05 | 3.604E-08 | -9.831E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.83 | mm | 0.115 | printed | lens table of Lens table 2 in text.md |
| f_2 | focal length | position 2 | 54.33 | mm | 0.217 | printed | lens table of Lens table 2 in text.md |
| f_3 | focal length | position 3 | 102.38 | mm | 0.41 | printed | lens table of Lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
