# Zoom lens, 11 elements, 6.28 to 61.57 mm, f/1.85 to 3

- lens: US7199942B2/example-2
- source: US7199942B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.28 to 61.57
- f_number: 1.85 to 3
- half_field_deg: 27.5 to 3.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the zoom lens system". It has 11 elements and 2 aspheric surfaces. The focal length is
6.28 to 61.57 mm at f/1.85 to 3, with a half field of 27.5 to 3.05 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.28 | 1.85 | 27.5 | 0.7 | 19.34 | 6.72 | 4.34 | 0.996513 |
| 2 | 19.77 | not given | not given | 12.54 | 7.5 | 3.17 | 7.89 | 0.998285 |
| 3 | 61.57 | 3 | 3.05 | 19.2 | 0.84 | 9.48 | 1.58 | 1.013462 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.498 | 1.2 | 2.0033 / 28.3 | element 1 |
| 2 | 22.737 | 4.78 | 1.5924 / 68.3 | element 2 |
| 3 | -687.265 | 0.2 | air |  |
| 4 | 20.473 | 3.33 | 1.5924 / 68.3 | element 3 |
| 5 | 87.94 | d5 | air |  |
| 6 | 66.529 | 0.7 | 1.696797 / 55.5 | element 4 |
| 7 | 5.916 | 2.95 | air |  |
| 8 | -14.937 | 0.6 | 1.48749 / 70.2 | element 5 |
| 9 | 14.803 | 0.57 | air |  |
| 10 | 10.951 | 1.15 | 1.92286 / 18.9 | element 6 |
| 11 | 20.569 | d11 | air |  |
| 12 | 9.943 | 3.05 | 1.6935 / 53.2 | element 7, asphere |
| 13 | -41.794 | 2 | air |  |
| 14 | infinity | 1.6 | air | stop |
| 15 | 80.742 | 0.6 | 1.805181 / 25.4 | element 8 |
| 16 | 6.725 | 2.53 | 1.48749 / 70.2 | element 9 |
| 17 | 293.66 | d17 | air | asphere |
| 18 | 12.639 | 2.3 | 1.804 / 46.6 | element 10 |
| 19 | -23.953 | 0.6 | 1.834 / 37.2 | element 11 |
| 20 | 603.052 | d20 | air |  |
| 21 | infinity | 2.21 | 1.51633 / 64.1 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 12 | -0.500073 | -6.09516E-05 | -2.37695E-07 |
| 17 | 5436.3 | 2.33393E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.28 | mm | 0.0251 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 19.77 | mm | 0.0791 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 61.57 | mm | 0.246 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
