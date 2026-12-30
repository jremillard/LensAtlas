# Zoom lens, 7 elements, 30.9 to 87.3 mm, f/4.73 to 12.24

- lens: US6064531A/example-9
- source: US6064531A
- example: Example 9, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 30.9 to 87.3
- f_number: 4.73 to 12.24
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 7 elements and 2
aspheric surfaces. The focal length is 30.9 to 87.3 mm at f/4.73 to 12.24. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d10 | d13 |
|---|---|---|---|---|---|---|
| 1 | 30.9 | 4.73 | not given | 2.5 | 18.26 | 5.954129 |
| 2 | 87.3 | 12.24 | not given | 17.418 | 1 | 72.037407 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.509 | 3.131 | 1.72825 / 28.46 | element 1 |
| 2 | 59.407 | 1.5 | 1.84666 / 23.78 | element 2 |
| 3 | 15.421 | d3 | air |  |
| 4 | infinity | 1.282 | air | stop |
| 5 | -9.164 | 1.5 | 1.8044 / 39.59 | element 3 |
| 6 | -43.73 | 0.25 | air |  |
| 7 | 187.747 | 2.432 | 1.72916 / 54.68 | element 4 |
| 8 | -17.17 | 0.2 | air |  |
| 9 | 54.599 | 2.705 | 1.48749 / 70.23 | element 5 |
| 10 | -12.639 | d10 | air | asphere |
| 11 | -44.826 | 2.5 | 1.72825 / 28.46 | element 6, asphere |
| 12 | -23.967 | 1.5 | 1.72916 / 54.68 | element 7 |
| 13 | 55.791 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -0.06032 | 1.41765E-04 | -2.34813E-06 | 1.73134E-07 | -4.13829E-09 |
| 11 | -0.86622 | 1.77658E-05 | -1.9692E-07 | 0 | 3.45778E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.9 | mm | 0.124 | printed | lens table of Example 9 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.957 | mm | 0.0238 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 87.3 | mm | 0.349 | printed | lens table of Example 9 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 72.061 | mm | 0.288 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
