# Zoom lens, 8 elements, 4.4 to 12.09 mm, f/3.55 to 6.94

- lens: US7529035B2/example-3
- source: US7529035B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.4 to 12.09
- f_number: 3.55 to 6.94
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens system and image pickup device".
It has 8 elements and 7 aspheric surfaces. The focal length is 4.4 to 12.09 mm at f/3.55 to 6.94.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 4.4 | 3.55 | not given | 1.08 | 5.418 | 0.488 | 0.497471 |
| 2 | 7.7 | 5.16 | not given | 2.76 | 1.345 | 2.882 | 0.49341 |
| 3 | 12.09 | 6.94 | not given | 1.033 | 0.4 | 5.553 | 0.495004 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.499 | 0.5 | 1.883 / 40.8 | element 1 |
| 2 | 7.519 | 1 | air |  |
| 3 | infinity | 4.88 | 1.90366 / 31.32 |  |
| 4 | infinity | d4 | air |  |
| 5 | -6.388 | 0.5 | 1.7725 / 49.36 | element 2, asphere |
| 6 | 7.99 | 0.01 | 1.514 / 42.83 | element 3 |
| 7 | 7.99 | 1.033 | 1.90366 / 31.32 | element 4 |
| 8 | -17.207 | d8 | air |  |
| 9 | infinity | 0 | air |  |
| 10 | 2.428 | 1.586 | 1.497 / 81.61 | element 5 |
| 11 | -7.354 | 0.363 | air |  |
| 12 | -34.785 | 0.7 | 1.6355 / 23.89 | element 6, asphere |
| 13 | 8.201 | 0.477 | air | asphere |
| 14 | infinity | 2.668 | air |  |
| 15 | -4.52 | 0.7 | 1.53048 / 55.72 | element 7, asphere |
| 16 | 19.118 | d16 | air | asphere |
| 17 | -6.659 | 1.299 | 1.6028 / 28.3 | element 8, asphere |
| 18 | -3.136 | 0.2 | air | asphere |
| 19 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 5 | 0 | -8.9951111E-05 | 1.1825219E-05 | -3.9586275E-06 | 4.0470829E-07 | 0 | 0 |
| 12 | 0 | -3.6204412E-02 | 1.3425046E-03 | 8.4209913E-04 | -4.527829E-06 | 0 | 0 |
| 13 | 0 | -2.8813056E-02 | 6.5696774E-03 | -2.889768E-04 | 4.7934063E-04 | 0 | 0 |
| 15 | 0 | -5.6638179E-02 | 1.0094347E-03 | 2.1079106E-03 | 9.7603176E-05 | 0 | 0 |
| 16 | 0 | -3.9790895E-02 | 6.9130197E-03 | -2.1312615E-04 | 4.3475116E-05 | 0 | 0 |
| 17 | 0 | -4.4005716E-03 | 1.4126293E-03 | -1.1386831E-05 | -2.1513702E-05 | 0 | 0 |
| 18 | 0 | 5.227818E-03 | 1.7967416E-03 | -1.8334812E-04 | 3.2896371E-05 | -6.5852086E-06 | 4.0258351E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.498 | mm | 0.006 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 7.7 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.498 | mm | 0.006 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 12.09 | mm | 0.0484 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.498 | mm | 0.00605 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
