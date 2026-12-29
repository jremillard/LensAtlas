# Zoom lens, 7 elements, 9 to 54 mm, f/2.8

- lens: US4995707A/embodiment-6
- source: US4995707A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 54
- f_number: 2.8
- half_field_deg: 25 to 4.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 7 elements
and 2 aspheric surfaces. The focal length is 9 to 54 mm at f/2.8, with a half field of 25 to 4.45
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d7 | d9 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 9 | 2.8 | 25 | 3 | 10.432 | 28.629 | 26.974545 |
| 2 | 22 | 2.8 | not given | 24.585 | 9.754 | 7.722 | 26.974609 |
| 3 | 54 | 2.8 | 4.45 | 36.3 | 3.852 | 1.909 | 26.974133 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.1254 | 2 | 1.80518 / 25.43 | element 1 |
| 2 | 46.2598 | 8.4086 | 1.60311 / 60.7 | element 2 |
| 3 | -373.7051 | 0.1046 | air |  |
| 4 | 36.3301 | 4.5 | 1.70154 / 41.24 | element 3 |
| 5 | 103.0265 | d5 | air |  |
| 6 | -24.8282 | 0.6877 | 1.883 / 40.78 | element 4 |
| 7 | 13.324 | d7 | air | asphere |
| 8 | -37.8187 | 1.5 | 1.84666 / 23.78 | element 5 |
| 9 | -16.876 | d9 | air |  |
| 10 | infinity | 10.2864 | air | stop |
| 11 | -8.8223 | 0.9 | 1.84666 / 23.78 | element 6 |
| 12 | -18.8043 | 0.5693 | air |  |
| 13 | 23.8366 | 4 | 1.60311 / 60.7 | element 7 |
| 14 | -9.5885 | d14 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -1.04E-04 | -6.26E-08 | -2.8412E-09 |
| 14 | 0 | 2.139E-04 | 8.4424E-07 | 1.434E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 22 | mm | 0.088 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 54 | mm | 0.216 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
