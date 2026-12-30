# Zoom lens, 5 elements, 39.3 to 86.6 mm, f/3.5

- lens: US6088534A/table-1
- source: US6088534A
- example: Table 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 86.6
- f_number: 3.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Camera having an aperture controllable shutter".
It has 5 elements and 4 aspheric surfaces. The focal length is 39.3 to 86.6 mm at f/3.5. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 39.3 | 3.5 | not given | 11.961 | 9.508777 |
| 2 | 58.5 | 3.5 | not given | 7.209 | 25.302902 |
| 3 | 86.6 | 3.5 | not given | 4.04 | 48.492494 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.799 | 1.8 | 1.5168 / 64.2 | element 1, asphere |
| 2 | 281.9 | 1.4 | air |  |
| 3 | -18.355 | 1 | 1.77551 / 37.9 | element 2 |
| 4 | -103.438 | 4.675 | air |  |
| 5 | 28.346 | 3.65 | 1.5168 / 64.2 | element 3 |
| 6 | -16.057 | d6 | air | asphere |
| 7 | -38.985 | 4 | 1.71736 / 29.42 | element 4, asphere |
| 8 | -32.892 | 6 | air |  |
| 9 | -10.697 | 1.044 | 1.7545 / 51.57 | element 5, asphere |
| 10 | -37.458 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 1.5 | -5.2378E-06 | -1.2372E-08 | 2.7882E-10 | 0 | 0 |
| 6 | -1 | 3.9596E-05 | 5.5255E-08 | -5.1195E-10 | -7.1142E-12 | 2.4917E-13 |
| 7 | 0 | 4.7003E-05 | 1.9984E-07 | -2.987E-10 | -3.8127E-11 | 4.0789E-13 |
| 9 | 0 | 3.3871E-06 | 9.6533E-08 | -4.6244E-09 | -7.9087E-11 | 1.4023E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 58.5 | mm | 0.234 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 86.6 | mm | 0.346 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
