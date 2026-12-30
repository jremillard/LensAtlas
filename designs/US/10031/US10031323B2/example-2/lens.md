# Zoom lens, 14 elements, 17.94 to 84.48 mm, f/2.94 to 6

- lens: US10031323B2/example-2
- source: US10031323B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.94 to 84.48
- f_number: 2.94 to 6
- half_field_deg: 33.34
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 4 aspheric surfaces. The focal length is 17.94 to 84.48
mm at f/2.94 to 6, with a half field of 33.34 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 22 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 17.94 | 2.94 | 33.34 | 0.58 | 16.03 | 2.62 | 11.61 | 13.186011 |
| 2 | 41.76 | 5 | 16.67 | 9.85 | 6.07 | 8.68 | 5.39 | 24.975448 |
| 3 | 84.48 | 6 | 33.34 | 19.17 | 1.28 | 14.2 | 2.39 | 30.256829 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.913 | 2 | 1.94595 / 18 | element 1 |
| 2 | 51.982 | 6.37 | 1.6968 / 55.5 | element 2 |
| 3 | 254.162 | 0.15 | air |  |
| 4 | 35.333 | 5.08 | 1.6968 / 55.5 | element 3 |
| 5 | 129.758 | d5 | air |  |
| 6 | 67.698 | 1.16 | 1.883 / 40.8 | element 4, asphere |
| 7 | 12.426 | 5.75 | air |  |
| 8 | -30.195 | 1.16 | 1.883 / 40.8 | element 5 |
| 9 | 41.751 | 0.14 | air |  |
| 10 | 27.001 | 3.17 | 1.94595 / 18 | element 6 |
| 11 | -60.641 | 2.89 | air |  |
| 12 | -20.826 | 0.93 | 1.854 / 40.4 | element 7, asphere |
| 13 | -65.343 | d13 | air |  |
| 14 | 21.18 | 3.89 | 1.6968 / 55.5 | element 8, asphere |
| 15 | 97.48 | 0.12 | air |  |
| 16 | 19.716 | 7.15 | 1.59282 / 68.6 | element 9 |
| 17 | -49.409 | 0.12 | air |  |
| 18 | 84.086 | 0.7 | 1.84666 / 23.8 | element 10 |
| 19 | 16.576 | 0.12 | air | asphere |
| 20 | 16.15 | 3.91 | 1.48749 / 70.2 | element 11 |
| 21 | -167.499 | 1.16 | air |  |
| 22 | infinity | d22 | air | stop |
| 23 | 1436.281 | 0.7 | 1.6968 / 55.5 | element 12 |
| 24 | 17.737 | 2.15 | 1.84666 / 23.8 | element 13 |
| 25 | 23.319 | d25 | air |  |
| 26 | 19.197 | 4.5 | 1.48749 / 70.2 | element 14 |
| 27 | 68.425 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -2.46987E-05 | -5.66166E-09 | 1.77393E-10 | -5.99554E-13 |
| 12 | 0.845178 | -5.64142E-06 | 7.45369E-08 | -1.38336E-09 | 1.23619E-11 |
| 14 | -0.101557 | -7.76908E-07 | -6.5427E-08 | -1.9514E-10 | 0 |
| 19 | 0.664216 | 5.15408E-05 | 2.33791E-07 | -9.76227E-10 | 1.37768E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.94 | mm | 0.0718 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.21 | mm | 0.0528 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 41.76 | mm | 0.167 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25 | mm | 0.1 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 84.48 | mm | 0.338 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 30.35 | mm | 0.121 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
