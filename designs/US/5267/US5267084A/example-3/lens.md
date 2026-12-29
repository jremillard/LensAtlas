# Zoom lens, 12 elements, 36.2 to 77.2 mm, f/2.9 to 4.73

- lens: US5267084A/example-3
- source: US5267084A
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 77.2
- f_number: 2.9 to 4.73
- half_field_deg: 31.26 to 15.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact, fast zoom lens system". It has 12
elements and one aspheric surface. The focal length is 36.2 to 77.2 mm at f/2.9 to 4.73, with a half
field of 31.26 to 15.18 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d17 | d23 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 2.9 | 31.26 | 4.5 | 12.623 | 8.295045 |
| 2 | 52.9 | 3.55 | 21.5 | 15.315 | 7.026 | 18.006442 |
| 3 | 77.2 | 4.73 | 15.18 | 20.235 | 2 | 34.692545 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.2 | 1.78472 / 25.68 | element 1 |
| 2 | 85.519 | 3.7 | 1.58913 / 61.18 | element 2 |
| 3 | 2436.379 | 0.2 | air |  |
| 4 | 35.92 | 4.5 | 1.56873 / 63.16 | element 3 |
| 5 | 574.778 | d5 | air |  |
| 6 | -49.356 | 1.1 | 1.72916 / 54.68 | element 4 |
| 7 | 18.495 | 2.027 | air |  |
| 8 | 24.76 | 2.5 | 1.80518 / 25.43 | element 5 |
| 9 | -151.234 | 2 | air |  |
| 10 | infinity | 2 | air | stop |
| 11 | -567.531 | 4 | 1.53172 / 48.9 | element 6 |
| 12 | -27.759 | 1.432 | air | asphere |
| 13 | -19.077 | 1.6 | 1.80518 / 25.43 | element 7 |
| 14 | 58.976 | 5.08 | 1.60311 / 60.7 | element 8 |
| 15 | -19.015 | 0.2 | air |  |
| 16 | -242.238 | 4.285 | 1.617 / 62.79 | element 9 |
| 17 | -20.359 | d17 | air |  |
| 18 | -61.608 | 3.2 | 1.71736 / 29.51 | element 10 |
| 19 | -26.124 | 1.731 | air |  |
| 20 | -34.091 | 1.8 | 1.72916 / 54.68 | element 11 |
| 21 | -340.771 | 4.004 | air |  |
| 22 | -21.489 | 2.1 | 1.6968 / 55.52 | element 12 |
| 23 | 912.716 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 5.5788E-05 | 1.8165E-07 | 2.0219E-10 | 6.2863E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.29 | mm | 0.0332 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 52.9 | mm | 0.212 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 18 | mm | 0.072 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 77.2 | mm | 0.309 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 34.69 | mm | 0.139 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
