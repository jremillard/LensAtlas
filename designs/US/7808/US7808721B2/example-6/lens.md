# Zoom lens, 7 elements, 8.14 to 23.37 mm, f/1.85 to 3.85

- lens: US7808721B2/example-6
- source: US7808721B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.14 to 23.37
- f_number: 1.85 to 3.85
- half_field_deg: 30.415 to 10.735
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system". It has 7 elements and 9
aspheric surfaces. The focal length is 8.14 to 23.37 mm at f/1.85 to 3.85, with a half field of
30.415 to 10.735 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 8 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d8 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 8.14 | 1.85 | 30.415 | 20.7 | 3.54 | 1.23 | 3.18 |
| 2 | 13.81 | 2.47 | 17.875 | 9.76 | 6.2 | 5.56 | 1.24 |
| 3 | 23.37 | 3.85 | 10.735 | 6.47 | 17.38 | 4.71 | 0.03 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.016 | 0.9 | 1.43875 / 94.93 | element 1, asphere |
| 2 | 15.461 | d2 | air | asphere |
| 3 | 14.701 | 2.06 | 1.7432 / 49.34 | element 2, asphere |
| 4 | -32.999 | 0.1 | air | asphere |
| 5 | 6.405 | 2.89 | 1.8061 / 40.92 | element 3, asphere |
| 6 | 33.244 | 0.5 | 2.00069 / 25.46 | element 4 |
| 7 | 4.856 | 1.72 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -8.94 | 0.8 | 1.92286 / 18.9 | element 5 |
| 10 | -16.611 | 0.18 | air |  |
| 11 | 45.839 | 2.55 | 1.8061 / 40.92 | element 6, asphere |
| 12 | -11.009 | d12 | air | asphere |
| 13 | -10.879 | 1 | 1.52542 / 55.78 | element 7, asphere |
| 14 | -7.731 | d14 | air | asphere |
| 15 | infinity | 0.74 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.519 | 3.69695E-05 | 5.65774E-08 | 0 | 3.73887E-12 |
| 2 | -2.161 | 4.21993E-05 | -1.75597E-07 | 8.9731E-09 | 0 |
| 3 | -0.175 | -9.06679E-06 | -3.5311E-07 | -2.44657E-08 | 2.47234E-10 |
| 4 | -17.775 | -2.80828E-05 | -1.49749E-07 | -1.08247E-08 | 1.49523E-10 |
| 5 | 0.037 | -3.97693E-05 | -1.02246E-06 | -1.04292E-09 | -2.3554E-13 |
| 11 | -11.838 | -1.64575E-04 | -3.82233E-06 | -2.40636E-07 | 0 |
| 12 | -0.837 | -6.41167E-05 | -6.74867E-06 | -4.23546E-08 | -2.74519E-09 |
| 13 | -2.908 | -1.08544E-03 | 4.99868E-05 | 0 | 0 |
| 14 | 0 | 0 | 4.25126E-05 | 1.52833E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.14 | mm | 0.0326 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 13.81 | mm | 0.0552 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 23.37 | mm | 0.0935 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
