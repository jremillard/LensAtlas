# Zoom lens, 8 elements, 5.93 to 45.22 mm, f/2.83 to 4.12

- lens: US7630142B2/example-4
- source: US7630142B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.93 to 45.22
- f_number: 2.83 to 4.12
- half_field_deg: 32.145 to 4.455
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Bent type zoom optical system and imaging
system using the same". It has 8 elements and 6 aspheric surfaces. The focal length is 5.93 to 45.22
mm at f/2.83 to 4.12. The table gives 3 positions.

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
| 1 | 5.93 | 2.83 | 32.145 | 1.05 | 23.52 | 7.4 | 4.76 | 5.39 |
| 2 | 18.59 | 3.85 | 10.7 | 14.21 | 10.36 | 1.09 | 10.32 | 6.14 |
| 3 | 45.22 | 4.12 | 4.455 | 23.57 | 0.99 | 0.8 | 12.87 | 3.88 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.112 | 1.45 | 1.92286 / 20.88 | element 1 |
| 2 | 37.564 | 0.1 | air |  |
| 3 | 22.459 | 4 | 1.7433 / 49.33 | element 2 |
| 4 | -122.386 | d4 | air | asphere |
| 5 | -30.875 | 1 | 1.8061 / 40.92 | element 3, asphere |
| 6 | 7.108 | 3 | air | asphere |
| 7 | 16.733 | 2.35 | 1.92286 / 18.9 | element 4 |
| 8 | 58.085 | d8 | air |  |
| 9 | infinity | 10 | air | stop |
| 10 | infinity | d10 | air |  |
| 11 | 12.581 | 3.92 | 1.58913 / 61.28 | element 5, asphere |
| 12 | -22.606 | 0.2 | air | asphere |
| 13 | 8.478 | 4.61 | 1.497 / 81.54 | element 6 |
| 14 | -24.391 | 0.7 | 1.90366 / 31.31 | element 7 |
| 15 | 7.231 | d15 | air |  |
| 16 | 22.237 | 2 | 1.52542 / 55.78 | element 8, asphere |
| 17 | -33.25 | d17 | air |  |
| 18 | infinity | 0.85 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.16293E-05 | 0 | 0 | 0 |
| 5 | 0 | 2.18771E-04 | -2.54903E-06 | 1.67156E-09 | 1.33293E-10 |
| 6 | 0 | -1.73246E-04 | -1.88427E-06 | -1.0322E-07 | -1.46082E-09 |
| 11 | 0 | -2.1085E-05 | 2.70967E-07 | -2.81874E-08 | 1.84433E-10 |
| 12 | 0 | 7.56637E-05 | 1.10687E-08 | -2.81308E-08 | 2.48539E-10 |
| 16 | 0 | -1.12645E-04 | -2.80056E-06 | 1.50577E-07 | 1.84171E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.93 | mm | 0.0237 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 18.59 | mm | 0.0744 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 45.22 | mm | 0.181 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
