# Zoom lens, 9 elements, 5.81 to 17.4 mm, f/2.17 to 5

- lens: US7248418B2/example-2
- source: US7248418B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.81 to 17.4
- f_number: 2.17 to 5
- half_field_deg: 27.3 to 9.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 9 elements and 4 aspheric surfaces. The focal length is 5.81 to 17.4 mm
at f/2.17 to 5, with a half field of 27.3 to 9.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d15 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.81 | 2.17 | 27.3 | 4.02 | 7.98 | 2.96 | 1 | 0.609844 |
| 2 | 11.23 | not given | not given | 1.66 | 5.58 | 1.01 | 7.71 | 0.609427 |
| 3 | 17.4 | 5 | 9.8 | 1.69 | 0.8 | 0.55 | 12.93 | 0.582582 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.207 | 0.8 | 1.696797 / 55.5 | element 1 |
| 2 | 10.567 | 2.5 | air |  |
| 3 | infinity | 6.5 | 1.696797 / 55.5 |  |
| 4 | infinity | d4 | air |  |
| 5 | -17.86 | 0.7 | 1.696797 / 55.5 | element 2 |
| 6 | 22.922 | 1.4 | 1.834 / 37.2 | element 3 |
| 7 | -37.907 | d7 | air |  |
| 8 | infinity | 0.7 | air | stop |
| 9 | 5.861 | 1.7 | 1.733997 / 51.5 | element 4 |
| 10 | 16.392 | 0.4 | air |  |
| 11 | -13.982 | 1.7 | 1.719995 / 50.2 | element 5 |
| 12 | -3.927 | 0.6 | 1.800999 / 35 | element 6 |
| 13 | -33.158 | 0.2 | air |  |
| 14 | 14.057 | 2 | 1.48749 / 70.2 | element 7, asphere |
| 15 | -4.784 | d15 | air | asphere |
| 16 | 1044.095 | 1.2 | 1.49171 / 57.4 | element 8, asphere |
| 17 | -2467.527 | 0.7 | air | asphere |
| 18 | -3.634 | 0.7 | 1.729157 / 54.7 | element 9 |
| 19 | -13.932 | d19 | air |  |
| 20 | infinity | 0.6 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 12.1465 | -3.99646E-03 | -2.24782E-04 | 9.20299E-06 | -3.28205E-06 |
| 15 | 0.331649 | 4.71148E-04 | -9.90586E-05 | 9.47969E-06 | -1.90976E-06 |
| 16 | -4707610 | 7.60243E-03 | -1.59383E-04 | 1.36597E-04 | -6.9402E-06 |
| 17 | -3933610 | 5.98738E-03 | 5.26927E-04 | -8.1347E-05 | 4.19792E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.81 | mm | 0.0232 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 11.23 | mm | 0.0449 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 17.4 | mm | 0.0696 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
