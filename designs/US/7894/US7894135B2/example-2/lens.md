# Zoom lens, 12 elements, 6.57 to 64.6 mm, f/3.6 to 5.67

- lens: US7894135B2/example-2
- source: US7894135B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.57 to 64.6
- f_number: 3.6 to 5.67
- half_field_deg: 27 to 2.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the lens". It has 12 elements and 2 aspheric surfaces. The focal length is 6.57 to 64.6 mm
at f/3.6 to 5.67, with a half field of 27 to 2.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d20 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.57 | 3.6 | 27 | 0.7 | 20.08 | 1.5 | 6.07 | 6.42 | 1.513824 |
| 2 | 32.31 | not given | not given | 14.46 | 3.81 | 4 | 2.63 | 9.87 | 1.513687 |
| 3 | 64.6 | 5.67 | 2.95 | 19.3 | 1.48 | 1.5 | 9.28 | 3.21 | 1.517055 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.377 | 1.3 | 1.805181 / 25.4 | element 1 |
| 2 | 21.174 | 4 | 1.496999 / 81.5 | element 2 |
| 3 | -240.1 | 0.1 | air |  |
| 4 | 19.793 | 2.4 | 1.603112 / 60.6 | element 3 |
| 5 | 53.667 | d5 | air |  |
| 6 | 44.81 | 0.7 | 1.882997 / 40.8 | element 4 |
| 7 | 5.91 | 2.91 | air |  |
| 8 | -31.654 | 0.6 | 1.696797 / 55.5 | element 5 |
| 9 | 18.575 | 0.4 | air |  |
| 10 | 10.881 | 1.7 | 1.92286 / 18.9 | element 6 |
| 11 | 28.343 | d11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 10.638 | 2 | 1.6935 / 53.2 | element 7 |
| 14 | -38.183 | 3.46 | air | asphere |
| 15 | 57.052 | 0.6 | 1.84666 / 23.9 | element 8 |
| 16 | 8.362 | 0.17 | air |  |
| 17 | 11.582 | 2.1 | 1.603112 / 60.6 | element 9 |
| 18 | -22.242 | d18 | air |  |
| 19 | -38.536 | 0.5 | 1.51633 / 64.1 | element 10 |
| 20 | 14.169 | d20 | air | asphere |
| 21 | 14.777 | 2.9 | 1.804 / 46.6 | element 11 |
| 22 | -17.837 | 0.6 | 1.84666 / 23.9 | element 12 |
| 23 | -69.384 | d23 | air |  |
| 24 | infinity | 1 | 1.51633 / 64.1 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | -153.867 | -1.73137E-04 | 1.468E-05 | -3.82811E-07 |
| 20 | -0.200596 | 7.52282E-07 | -6.45104E-07 | 1.81296E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.57 | mm | 0.0263 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 32.31 | mm | 0.129 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 64.6 | mm | 0.258 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
