# Zoom lens, 9 elements, 23.58 to 91.08 mm, f/5.7 to 9.9

- lens: US6075654A/table-3
- source: US6075654A
- example: Table 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 23.58 to 91.08
- f_number: 5.7 to 9.9
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Three-group zoom lens". It has 9
elements and 4 aspheric surfaces. The focal length is 23.58 to 91.08 mm at f/5.7 to 9.9, with a half
field of 36.9 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 23.58 | 5.7 | 36.9 | 1.215 | 7.771 | 4.100193 |
| 2 | 91.08 | 9.9 | not given | 7.487 | 1.499 | 49.533445 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.949 | 1.25 | 1.57462 / 41 | element 1 |
| 2 | 60.539 | 0.89 | air |  |
| 3 | -24.124 | 1.2 | 1.834 / 38 | element 2 |
| 4 | -314.036 | 0.1 | air |  |
| 5 | 12.742 | 3.13 | 1.48749 / 70.4 | element 3 |
| 6 | 500.956 | 2 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -15 | 1 | 1.69814 / 56.6 | element 4 |
| 9 | -27.729 | 0.1 | air |  |
| 10 | 12.97 | 1.72 | 1.48749 / 70.4 | element 5 |
| 11 | -77.67 | 1.84 | air |  |
| 12 | 19.243 | 1 | 1.834 / 23.3 | element 6 |
| 13 | 13.276 | 0.46 | air |  |
| 14 | 23.78 | 1.92 | 1.63915 / 34.3 | element 7, asphere |
| 15 | -24.707 | d15 | air | asphere |
| 16 | -8.136 | 1.4 | 1.49023 / 57.5 | element 8, asphere |
| 17 | -12.175 | 0.2 | air | asphere |
| 18 | -10.765 | 1.3 | 1.6598 / 58.5 | element 9 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0.0024559 | -4.698024E-05 | -4.017274E-07 | -7.777721E-09 | -1.773247E-10 |
| 15 | -0.5266358 | 9.636409E-05 | 4.45921E-07 | 5.504593E-09 | 1.806336E-10 |
| 16 | -1.2573678 | 2.272877E-05 | 4.98837E-08 | 2.458134E-09 | -3.671636E-13 |
| 17 | 0.6945834 | 9.168558E-06 | -8.728985E-08 | -7.295418E-09 | 7.104474E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.58 | mm | 0.0943 | printed | lens table of Table 3 in text.md |
| f_2 | focal length | position 2 | 91.08 | mm | 0.364 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
