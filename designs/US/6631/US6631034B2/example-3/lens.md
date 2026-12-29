# Zoom lens, 14 elements, 14.36 to 139.5 mm, f/3.54 to 4.53

- lens: US6631034B2/example-3
- source: US6631034B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.36 to 139.5
- f_number: 3.54 to 4.53
- half_field_deg: 38.95 to 4.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 14 elements and
5 aspheric surfaces. The focal length is 14.36 to 139.5 mm at f/3.54 to 4.53, with a half field of
38.95 to 4.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d17 | d20 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.36 | 3.545 | 38.95 | 0.97 | 15.4 | 1 | 20.224 | 36.514625 |
| 2 | 39.999 | 4.003 | 15.25 | 15.778 | 5.171 | 14.747 | 5.799 | 51.842786 |
| 3 | 139.5 | 4.525 | 4.3 | 40 | 1.21 | 32 | 1.792 | 33.452412 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.732 | 1.6 | 1.80518 / 25.42 | element 1 |
| 2 | 47.237 | 8.9 | 1.48749 / 70.23 | element 2 |
| 3 | -398.817 | 0.11 | air |  |
| 4 | 42.021 | 5.35 | 1.497 / 81.54 | element 3 |
| 5 | 149.196 | d5 | air |  |
| 6 | -147.617 | 0.9 | 1.7725 / 49.6 | element 4, asphere |
| 7 | 16.774 | 5.378 | air |  |
| 8 | -22.211 | 0.7 | 1.6968 / 55.53 | element 5, asphere |
| 9 | -48.234 | 0.1 | air |  |
| 10 | 69.838 | 2.77 | 1.84666 / 23.78 | element 6 |
| 11 | -38.51 | 1.277 | air |  |
| 12 | -17.468 | 0.7 | 1.72916 / 54.68 | element 7 |
| 13 | -2365.754 | d13 | air |  |
| 14 | infinity | 0.6 | air | stop |
| 15 | 27.369 | 4.6 | 1.48749 / 70.23 | element 8, asphere |
| 16 | -13.171 | 0.65 | 1.6398 / 34.46 | element 9 |
| 17 | -19.067 | d17 | air |  |
| 18 | -37.48 | 1.95 | 1.84666 / 23.78 | element 10 |
| 19 | -17.868 | 0.7 | 1.7725 / 49.6 | element 11 |
| 20 | 131.487 | d20 | air |  |
| 21 | 63.502 | 7 | 1.6968 / 55.53 | element 12 |
| 22 | -21.414 | 2.773 | 1.72825 / 28.46 | element 13 |
| 23 | 176.117 | 1.253 | air |  |
| 24 | 35.052 | 7.35 | 1.497 / 81.54 | element 14, asphere |
| 25 | -30.067 | d25 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.9362E-05 | -1.3687E-08 | 3.7527E-10 | 0 |
| 8 | 0 | -6.28E-07 | 1.2118E-07 | -7.9695E-09 | 6.1511E-11 |
| 15 | 0 | -3.9638E-05 | 1.1506E-07 | -2.7496E-10 | 4.445E-12 |
| 24 | 0 | -1.1293E-05 | 6.9776E-09 | -3.6914E-11 | 1.4997E-13 |
| 25 | 0 | 8.188E-06 | 9.6575E-09 | -7.6566E-11 | 2.551E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.36 | mm | 0.0574 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.515 | mm | 0.146 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 39.999 | mm | 0.16 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.844 | mm | 0.207 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 139.5 | mm | 0.558 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 33.453 | mm | 0.134 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
