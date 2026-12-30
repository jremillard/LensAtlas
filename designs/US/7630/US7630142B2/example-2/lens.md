# Zoom lens, 8 elements, 5.95 to 44.74 mm, f/2.78 to 4.02

- lens: US7630142B2/example-2
- source: US7630142B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.95 to 44.74
- f_number: 2.78 to 4.02
- half_field_deg: 32.275 to 4.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Bent type zoom optical system and imaging
system using the same". It has 8 elements and 6 aspheric surfaces. The focal length is 5.95 to 44.74
mm at f/2.78 to 4.02. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.95 | 2.78 | 32.275 | 1.14 | 21.44 | 7.21 | 4.48 | 5.33 |
| 2 | 18.7 | 3.78 | 10.61 | 14.02 | 8.5 | 0.87 | 9.28 | 6.91 |
| 3 | 44.74 | 4.02 | 4.5 | 23.77 | 1.08 | 0.8 | 11.96 | 4.23 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.215 | 1.45 | 1.8081 / 22.76 | element 1 |
| 2 | 22.187 | 0.1 | air |  |
| 3 | 19.116 | 5.1 | 1.58913 / 61.28 | element 2 |
| 4 | -112.861 | d4 | air | asphere |
| 5 | -20.825 | 1 | 1.8061 / 40.92 | element 3, asphere |
| 6 | 7.45 | 3.2 | air | asphere |
| 7 | 21.082 | 2.05 | 1.92286 / 18.9 | element 4 |
| 8 | 204.903 | d8 | air |  |
| 9 | infinity | 10 | air | stop |
| 10 | infinity | d10 | air |  |
| 11 | 11.707 | 4.35 | 1.58913 / 61.28 | element 5, asphere |
| 12 | -22.192 | 0.2 | air | asphere |
| 13 | 9.203 | 4.44 | 1.497 / 81.54 | element 6 |
| 14 | -17.989 | 0.97 | 1.90366 / 31.31 | element 7 |
| 15 | 7.821 | d15 | air |  |
| 16 | 17.634 | 2 | 1.52542 / 55.78 | element 8, asphere |
| 17 | -61.206 | d17 | air |  |
| 18 | infinity | 0.85 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.13511E-05 | -1.0745E-08 | 6.85102E-11 | -1.05519E-13 |
| 5 | 0 | 2.18566E-04 | -2.8294E-07 | -2.24959E-08 | 2.03799E-10 |
| 6 | 0 | -2.58889E-04 | 3.14646E-06 | -1.16884E-07 | -2.20849E-10 |
| 11 | 0 | -6.941E-05 | 1.1658E-06 | -3.06814E-08 | -1.22162E-11 |
| 12 | 0 | 2.59535E-05 | 1.73196E-06 | -5.05624E-08 | 2.44892E-10 |
| 16 | 0 | -1.24682E-04 | -3.73536E-06 | 2.68726E-07 | -3.36559E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.95 | mm | 0.0238 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 18.7 | mm | 0.0748 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 44.74 | mm | 0.179 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
