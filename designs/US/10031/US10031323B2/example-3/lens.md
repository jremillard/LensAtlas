# Zoom lens, 13 elements, 16.61 to 78.21 mm, f/2.07 to 6

- lens: US10031323B2/example-3
- source: US10031323B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.61 to 78.21
- f_number: 2.07 to 6
- half_field_deg: 35.39
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 3 aspheric surfaces. The focal length is 16.61 to 78.21
mm at f/2.07 to 6, with a half field of 35.39 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 20 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d20 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.61 | 2.07 | 35.39 | 2.15 | 22.55 | 2.62 | 7.41 | 14.812097 |
| 2 | 41.76 | 4.64 | 17.695 | 14.73 | 7.13 | 7.07 | 4.14 | 27.132525 |
| 3 | 78.21 | 6 | 35.39 | 26.99 | 1.16 | 16.13 | 1.96 | 26.151358 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.228 | 2 | 1.94595 / 18 | element 1 |
| 2 | 47.456 | 5.17 | 1.6968 / 55.5 | element 2 |
| 3 | 88.16 | 0.15 | air |  |
| 4 | 41.871 | 4.94 | 1.6968 / 55.5 | element 3 |
| 5 | 142.283 | d5 | air |  |
| 6 | 142.378 | 1.2 | 1.883 / 40.8 | element 4 |
| 7 | 13.179 | 6.05 | air |  |
| 8 | -47.464 | 0.9 | 1.883 / 40.8 | element 5 |
| 9 | 35.446 | 0.87 | air |  |
| 10 | 28.835 | 2.9 | 1.94595 / 18 | element 6 |
| 11 | 1740.64 | d11 | air |  |
| 12 | 15.453 | 5.04 | 1.7725 / 49.6 | element 7, asphere |
| 13 | 72.432 | 2.84 | air |  |
| 14 | 123.084 | 2.65 | 1.59282 / 68.6 | element 8 |
| 15 | -45.869 | 0.12 | air |  |
| 16 | -69.44 | 0.7 | 1.84666 / 23.8 | element 9 |
| 17 | 25.116 | 0.07 | air | asphere |
| 18 | 17.263 | 3.62 | 1.59282 / 68.6 | element 10 |
| 19 | -87.337 | 1.16 | air |  |
| 20 | infinity | d20 | air | stop |
| 21 | 349.729 | 0.7 | 1.6935 / 53.2 | element 11 |
| 22 | 17.4 | 2.27 | 1.71736 / 29.5 | element 12 |
| 23 | 25.276 | d23 | air |  |
| 24 | 19.082 | 4.93 | 1.48749 / 70.2 | element 13, asphere |
| 25 | 78.743 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.646132 | 2.37777E-05 | 6.99525E-08 | 1.7453E-10 | 0 |
| 17 | 1.62306 | 7.24456E-05 | 5.40826E-07 | -1.74497E-09 | 5.2814E-11 |
| 24 | 0 | -3.46423E-05 | 3.25939E-08 | -1.6235E-10 | 5.24958E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.61 | mm | 0.0664 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.83 | mm | 0.0593 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 41.76 | mm | 0.167 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.15 | mm | 0.109 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 78.21 | mm | 0.313 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 26.2 | mm | 0.105 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
