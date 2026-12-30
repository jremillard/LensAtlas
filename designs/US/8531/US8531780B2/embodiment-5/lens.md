# Miniature camera lens, 4 elements, 4.23 mm, f/2.4

- lens: US8531780B2/embodiment-5
- source: US8531780B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.23
- f_number: 2.4
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical imaging lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 4.23 mm at f/2.4, with a
half field of 38.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.56165 | 1.091 | 1.53 / 55.8 | element 1, asphere |
| 2 | 1.05441 | 1.9 | air | asphere |
| 3 | 2.36183 | 1.238 | 1.544 / 55.9 | element 2, asphere |
| 4 | -5.6328 | 0.193 | air | asphere |
| 5 | infinity | 0.592 | air | stop |
| 6 | -21.6307 | 0.339 | 1.634 / 23.8 | element 3, asphere |
| 7 | 2.73539 | 0.115 | air | asphere |
| 8 | 9.498 | 0.934 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.2098 | 3 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.5 | air |  |
| 12 | infinity | 0.4 | 1.517 / 64.2 |  |
| 13 | infinity | 0.499 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.29342 | 1.49176E-02 | -3.43622E-03 | 1.86288E-04 | -7.66727E-07 | -2.03207E-07 | 0 | 0 |
| 2 | -0.978536 | 3.97373E-02 | 2.81602E-04 | -1.61664E-03 | 2.6158E-04 | -2.3732E-04 | 2.71987E-05 | 0 |
| 3 | -0.880537 | 1.56457E-02 | 4.20254E-03 | -1.15573E-03 | 1.06722E-03 | -6.1799E-04 | 2.4422E-04 | -3.06762E-05 |
| 4 | 2.31172 | 3.5377E-03 | 5.32488E-03 | -1.96488E-03 | 1.04325E-03 | -5.32378E-05 | -6.5362E-05 | 1.09514E-05 |
| 6 | -1 | -1.64249E-01 | 8.92677E-02 | -4.47876E-02 | 1.45668E-02 | -9.97343E-03 | 4.66106E-03 | -9.38111E-04 |
| 7 | -13.4977 | -8.09283E-02 | 3.73626E-02 | -2.84036E-03 | -5.32865E-03 | 2.02829E-03 | -3.64834E-05 | -7.14048E-05 |
| 8 | -1 | -4.86129E-03 | -1.52744E-02 | 1.81842E-02 | -5.01877E-03 | -7.05078E-04 | 6.49436E-04 | -9.96671E-05 |
| 9 | -0.403376 | 1.1522E-02 | 6.22065E-03 | -5.48372E-03 | 5.19398E-03 | -2.06127E-03 | 4.75093E-04 | -4.91615E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.23 | mm | 0.052 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths of the four elements follow from the table to all digits, but the
  printed focal length of the whole lens is 0.4 to 0.9 % longer than the calculated one in
  embodiments 2 to 5 alike. The patent must mean something slightly different.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 4.198 mm and the patent prints 4.23. The cause is not known; real
  rays focus sharply at the printed image plane. The tolerance of the expected value is wide enough
  for this.
