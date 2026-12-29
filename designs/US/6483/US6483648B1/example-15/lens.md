# Zoom lens, 12 elements, 14.36 to 140.5 mm, f/3.5 to 4.15

- lens: US6483648B1/example-15
- source: US6483648B1
- example: Example 15, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.36 to 140.5
- f_number: 3.5 to 4.15
- half_field_deg: 37.4 to 4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 12 elements and 6
aspheric surfaces. The focal length is 14.36 to 140.5 mm at f/3.5 to 4.15, with a half field of 37.4
to 4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d16 | d18 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.36 | 3.5 | 37.4 | 0.9 | 14.169 | 1.14 | 18 | 32.549288 |
| 2 | 40.287 | 3.715 | 13.75 | 21.625 | 6.44 | 9.5 | 12.253 | 41.36832 |
| 3 | 140.5 | 4.15 | 4 | 35 | 1.122 | 43.063 | 0.15 | 39.992177 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.455 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 48.394 | 8.3 | 1.60311 / 60.64 | element 2 |
| 3 | -475.695 | 0.1 | air |  |
| 4 | 39.058 | 4.7 | 1.497 / 81.54 | element 3 |
| 5 | 173.878 | d5 | air |  |
| 6 | 249.686 | 0.85 | 1.8044 / 39.59 | element 4, asphere |
| 7 | 15.55 | 5.378 | air |  |
| 8 | -37.13 | 0.85 | 1.7725 / 49.6 | element 5, asphere |
| 9 | 27.693 | 0.1 | air |  |
| 10 | 25.326 | 4.7 | 1.84666 / 23.78 | element 6 |
| 11 | -33.814 | 3.393 | air |  |
| 12 | -20.408 | 0.75 | 1.6968 / 55.53 | element 7 |
| 13 | 47.449 | d13 | air |  |
| 14 | infinity | 0.85 | air | stop |
| 15 | 18.878 | 3.75 | 1.497 / 81.54 | element 8, asphere |
| 16 | -22.392 | d16 | air | asphere |
| 17 | -50.167 | 0.75 | 1.6516 / 58.55 | element 9 |
| 18 | 81.16 | d18 | air |  |
| 19 | 26.65 | 4.98 | 1.497 / 81.54 | element 10 |
| 20 | -36.101 | 0.7 | 1.72151 / 29.23 | element 11 |
| 21 | 167.248 | 0.1 | air |  |
| 22 | 38.733 | 3.299 | 1.497 / 81.54 | element 12, asphere |
| 23 | -43.922 | d23 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.356E-05 | -2.7838E-08 | 2.7765E-10 | 0 |
| 8 | 0 | -1.8704E-05 | -4.2196E-08 | -1.5662E-09 | 5.1874E-12 |
| 15 | 0 | -5.0036E-05 | -7.7701E-08 | 3.3163E-10 | -8.6465E-13 |
| 16 | 0 | -3.6933E-06 | -1.6996E-08 | -4.5515E-10 | 2.6501E-12 |
| 22 | 0 | -1.4727E-05 | 1.8739E-08 | -8.4912E-10 | -3.0859E-13 |
| 23 | 0 | 1.5156E-05 | 2.186E-08 | -9.308E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.36 | mm | 0.0574 | printed | lens table of Example 15 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 32.549 | mm | 0.13 | printed | lens table of Example 15 in text.md |
| f_2 | focal length | position 2 | 40.287 | mm | 0.161 | printed | lens table of Example 15 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.368 | mm | 0.165 | printed | lens table of Example 15 in text.md |
| f_3 | focal length | position 3 | 140.5 | mm | 0.562 | printed | lens table of Example 15 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.987 | mm | 0.16 | printed | lens table of Example 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
