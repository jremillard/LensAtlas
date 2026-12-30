# Zoom lens, 6 elements, 6.615 to 19.116 mm, f/3.48 to 5.79

- lens: US7471459B2/example-16
- source: US7471459B2
- example: Example 16, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.615 to 19.116
- f_number: 3.48 to 5.79
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 6 elements and 4 aspheric surfaces. The focal length is 6.615 to 19.116 mm
at f/3.48 to 5.79. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 6.615 | 3.48 | not given | 13.28 | 3.16 | 5.29 |
| 2 | 12.686 | 4.58 | not given | 4.15 | 3.09 | 9.64 |
| 3 | 19.116 | 5.79 | not given | 0.9 | 3.96 | 13.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.044 | 1 | 1.8061 / 40.92 | element 1 |
| 2 | 4.637 | 1.67 | air | asphere |
| 3 | 6.786 | 1.58 | 2.00069 / 25.46 | element 2 |
| 4 | 10 | d4 | air |  |
| 5 | infinity | -0.5 | air | stop |
| 6 | 4.414 | 2.63 | 1.7432 / 49.34 | element 3, asphere |
| 7 | 10 | 0.5 | 1.80518 / 25.42 | element 4 |
| 8 | 3.572 | 1.06 | 1.58313 / 59.38 | element 5 |
| 9 | 9.779 | d9 | air | asphere |
| 10 | 12.767 | 1.2 | 1.52511 / 56.22 | element 6, asphere |
| 11 | 450.005 | d11 | air |  |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.086 | 9.62928E-04 | 5.95705E-06 | 3.29554E-07 | 1.16736E-09 |
| 6 | -0.954 | 1.31409E-03 | 2.98474E-05 | 4.67221E-06 | -3.7704E-07 |
| 9 | 0 | 3.73309E-03 | 5.31664E-04 | -3.88576E-05 | 1.32383E-05 |
| 10 | 0 | -2.15582E-04 | 2.64093E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.615 | mm | 0.0265 | printed | lens table of Example 16 in text.md |
| f_2 | focal length | position 2 | 12.686 | mm | 0.0507 | printed | lens table of Example 16 in text.md |
| f_3 | focal length | position 3 | 19.116 | mm | 0.0765 | printed | lens table of Example 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
