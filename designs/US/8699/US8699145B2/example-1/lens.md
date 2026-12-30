# Zoom lens, 7 elements, 4.749 to 13.295 mm, f/2.884 to 5.102

- lens: US8699145B2/example-1
- source: US8699145B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.749 to 13.295
- f_number: 2.884 to 5.102
- half_field_deg: 30.07 to 11.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Optical Logic Inc. from the patent "Zoom lens". It has 7 elements and 8 aspheric
surfaces. The focal length is 4.749 to 13.295 mm at f/2.884 to 5.102, with a half field of 30.07 to
11.69 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d9 | d14 |
|---|---|---|---|---|---|---|
| 1 | 4.749 | 2.884 | 30.07 | 1.1 | 8.74 | 2.3 |
| 2 | 8.782 | 3.954 | 17.39 | 2.96 | 3.133 | 6.047 |
| 3 | 13.295 | 5.102 | 11.69 | 1.096 | 1.395 | 9.649 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.478 | 1.8 | 1.7433 / 49.2 | element 1, asphere |
| 2 | -55.52 | 0.8 | 1.6968 / 55.4 | element 2 |
| 3 | 13.137 | 1.5 | air |  |
| 4 | infinity | 7.5 | 1.713 / 53.9 |  |
| 5 | infinity | d5 | air |  |
| 6 | 18.503 | 1.15 | 1.585 / 29 | element 3, asphere |
| 7 | -27.875 | 0.46 | air | asphere |
| 8 | -5.468 | 0.58 | 1.48749 / 70.4 | element 4 |
| 9 | 14.153 | d9 | air |  |
| 10 | infinity | 0.13 | air | stop |
| 11 | 2.989 | 1.84 | 1.497 / 81.6 | element 5, asphere |
| 12 | -11.138 | 0.06 | air |  |
| 13 | 6.568 | 0.6 | 1.6142 / 26 | element 6, asphere |
| 14 | 3.25 | d14 | air | asphere |
| 15 | -15.306 | 0.8 | 1.585 / 29 | element 7, asphere |
| 16 | -11.984 | 0.37 | air | asphere |
| 17 | infinity | 0.368 | 1.51633 / 64.1 |  |
| 18 | infinity | 5.1642 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 20.52143 | 1.015143E-04 | -8.811005E-07 | 5.565668E-09 | 1.531546E-11 | 0 | 0 | 0 |
| 6 | -29.69296 | -1.196055E-03 | -1.145242E-04 | -4.614369E-07 | 9.151571E-07 | 6.500939E-08 | -4.931845E-09 | 0 |
| 7 | 85.91779 | -2.298692E-03 | -8.216639E-05 | 7.023846E-06 | 1.487953E-06 | 0 | 0 | 0 |
| 11 | -0.7684345 | 1.644499E-03 | -1.12299E-05 | 0 | 0 | 0 | 0 | 0 |
| 13 | -2.465631 | -1.769724E-04 | -1.065986E-06 | -3.277189E-06 | -4.556242E-06 | 0 | 0 | 0 |
| 14 | 0.8896107 | 2.327823E-03 | 4.309453E-04 | -4.552548E-05 | 5.360653E-06 | 8.138525E-06 | 9.316258E-07 | -1.176982E-06 |
| 15 | -194.2805 | -1.715586E-03 | 4.349233E-04 | 0 | 0 | 0 | 0 | 0 |
| 16 | -97.32677 | -2.453875E-03 | 4.255372E-04 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.749 | mm | 0.019 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 8.782 | mm | 0.0351 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 13.295 | mm | 0.0532 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.1642 | mm | 0.03 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.1642 | mm | 0.03 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5.1642 | mm | 0.03 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
