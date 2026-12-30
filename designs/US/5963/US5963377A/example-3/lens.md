# Zoom lens, 8 elements, 8.2 to 20.9 mm, f/3.61 to 6.97

- lens: US5963377A/example-3
- source: US5963377A
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.2 to 20.9
- f_number: 3.61 to 6.97
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking optical system for video shooting". It has
8 elements and 5 aspheric surfaces. The focal length is 8.2 to 20.9 mm at f/3.61 to 6.97. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d15 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 8.2 | 3.61 | not given | 7.492 | 1.252 | 1.5 | 1.014169 |
| 2 | 12.5 | 4.95 | not given | 4.574 | 0.754 | 4.916 | 1.017175 |
| 3 | 20.9 | 6.97 | not given | 0.533 | 1.023 | 8.687 | 1.023655 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.152 | 0.51 | 1.85 / 40.04 | element 1 |
| 2 | 5.775 | 0.72 | air |  |
| 3 | 6.688 | 1.7 | 1.84666 / 23.82 | element 2 |
| 4 | 13.68 | d4 | air |  |
| 5 | 3.457 | 1.3 | 1.57885 / 69.57 | element 3, asphere |
| 6 | -42.701 | 0.1 | air | asphere |
| 7 | -69.221 | 1.1 | 1.84666 / 23.82 | element 4 |
| 8 | 4.381 | 0.55 | air |  |
| 9 | 8.663 | 1.1 | 1.68893 / 31.16 | element 5 |
| 10 | -6.568 | 0.36 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -35.09 | 1.15 | 1.5834 / 30.23 | element 6, asphere |
| 13 | -6.027 | 0.94 | air | asphere |
| 14 | -3.416 | 0.287 | 1.805 / 40.97 | element 7 |
| 15 | 89.446 | d15 | air |  |
| 16 | infinity | 1.8 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.2 | air |  |
| 18 | infinity | 1.8 | 1.6405 / 60.08 | element 8 |
| 19 | -7.362 | d19 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -1.2984E-03 | 7.1115E-05 | -8.2696E-05 | 1.417E-05 | -1.3231E-06 |
| 6 | 0 | 2.2699E-03 | 9.5246E-06 | -4.9897E-05 | 8.8097E-06 | -9.2206E-07 |
| 12 | 0 | 1.0377E-03 | -2E-04 | 6.1465E-05 | -6.8328E-06 | 3.9082E-07 |
| 13 | 0 | -4.4632E-04 | 6.4726E-06 | -1.4339E-06 | -1.4809E-07 | -1.0771E-05 |
| 19 | 0 | 5.3029E-06 | 4.8264E-10 | -2.4088E-10 | -1.6001E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.2 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 12.5 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 20.9 | mm | 0.0836 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
