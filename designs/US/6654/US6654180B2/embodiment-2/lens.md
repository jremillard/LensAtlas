# Zoom lens, 5 elements, 8.79 to 16.26 mm, f/3.3 to 4.3

- lens: US6654180B2/embodiment-2
- source: US6654180B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 8.79 to 16.26
- f_number: 3.3 to 4.3
- half_field_deg: 28.65 to 16.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Three-group zoom lens". It has 5
elements and 4 aspheric surfaces. The focal length is 8.79 to 16.26 mm at f/3.3 to 4.3, with a half
field of 28.65 to 16.45 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 8.79 | 3.3 | 28.65 | 12.277 | 9.413 | 0.000178 |
| 2 | 16.26 | 4.3 | 16.45 | 2.74 | 14.781 | 0.000083 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.2065 | 1.7 | 1.8061 / 40.7 | element 1, asphere |
| 2 | 6.0911 | 1.83026 | air |  |
| 3 | 8.1156 | 2.05936 | 1.80519 / 25.4 | element 2 |
| 4 | 14.9727 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 5.6106 | 2.2547 | 1.6935 / 53.2 | element 3, asphere |
| 7 | -21.3192 | 0.38539 | air | asphere |
| 8 | 15.6223 | 0.65 | 1.84667 / 23.8 | element 4 |
| 9 | 5.0857 | 3.625 | air |  |
| 10 | 25.6295 | 1.5 | 1.56865 / 58.1 | element 5, asphere |
| 11 | -72.4521 | d11 | air |  |
| 12 | infinity | 1.51 | 1.5168 / 64.2 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -5.45916 | 1.10676E-04 | -1.51234E-06 | 1.02278E-07 | -1.45462E-09 |
| 6 | -0.434145 | -1.74707E-04 | -1.38158E-05 | 1.76621E-06 | -3.27037E-08 |
| 7 | -0.003517 | 4.6839E-04 | -7.31844E-06 | 8.49719E-07 | 2.30317E-08 |
| 10 | -1.0000001 | -1.53659E-04 | -1.2561E-05 | -9.1039E-07 | 7.27414E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.79 | mm | 0.0352 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 16.26 | mm | 0.065 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
