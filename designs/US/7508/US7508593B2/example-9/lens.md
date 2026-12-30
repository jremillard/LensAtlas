# Zoom lens, 14 elements, 6.44 to 62.36 mm, f/3.57 to 5.08

- lens: US7508593B2/example-9
- source: US7508593B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.44 to 62.36
- f_number: 3.57 to 5.08
- half_field_deg: 30.27 to 3.28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Bent type zoom optical system, and imager,
information processor and electronic camera apparatus incorporating the same". It has 14 elements
and 7 aspheric surfaces. The focal length is 6.44 to 62.36 mm at f/3.57 to 5.08. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 | d18 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.44 | 3.57 | 30.27 | 0.7 | 14.44 | 15.67 | 4.96 | 11.3 |
| 2 | 20.09 | 4.34 | 9.905 | 8.77 | 6.37 | 6.98 | 12.9 | 11.99 |
| 3 | 62.36 | 5.08 | 3.28 | 14.64 | 0.5 | 0.5 | 28.39 | 3.04 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -64.67 | 1.25 | 1.92286 / 20.88 | element 1 |
| 2 | 30.494 | 1.56 | air |  |
| 3 | infinity | 20 | 1.834 / 37.16 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 114.464 | 3.17 | 1.6968 / 55.53 | element 2 |
| 6 | -38.386 | 0.2 | air |  |
| 7 | 23.128 | 3.92 | 1.6935 / 53.21 | element 3, asphere |
| 8 | -322.036 | d8 | air | asphere |
| 9 | -67.975 | 1 | 1.8061 / 40.92 | element 4, asphere |
| 10 | 10.089 | 1.37 | air | asphere |
| 11 | 23.016 | 0.81 | 1.834 / 37.16 | element 5 |
| 12 | 10.668 | 2.03 | 1.92286 / 20.88 | element 6 |
| 13 | 21.335 | d13 | air |  |
| 14 | 20.258 | 1.98 | 1.92286 / 20.88 | element 7 |
| 15 | -740.255 | 0.5 | air |  |
| 16 | infinity | 2.11 | air | stop |
| 17 | -17.995 | 0.85 | 1.834 / 37.16 | element 8 |
| 18 | 117.465 | d18 | air |  |
| 19 | 11.657 | 3.9 | 1.497 / 81.54 | element 9, asphere |
| 20 | -15.841 | 0.2 | air | asphere |
| 21 | 27.564 | 2.23 | 1.497 / 81.54 | element 10 |
| 22 | -40.777 | 0.2 | air |  |
| 23 | 180.998 | 2.89 | 1.6968 / 55.53 | element 11 |
| 24 | -10.493 | 0.7 | 1.801 / 34.97 | element 12 |
| 25 | 14.866 | d25 | air |  |
| 26 | -12.694 | 0.65 | 1.834 / 37.16 | element 13 |
| 27 | 41.493 | 4.01 | 1.58313 / 59.46 | element 14 |
| 28 | -8.418 | d28 | air | asphere |
| 29 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 30 | infinity | 0.5 | air |  |
| 31 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 32 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -4.31402E-06 | -1.83743E-07 | 4.94881E-10 | -9.4038E-13 |
| 8 | 0 | 2.32835E-06 | -2.37973E-07 | 1.22776E-09 | -2.5691E-12 |
| 9 | 0 | 3.42561E-04 | -1.05609E-05 | 1.65002E-07 | -9.18239E-10 |
| 10 | 0 | 2.32337E-04 | -1.09099E-05 | 1.29889E-07 | -3.99747E-10 |
| 19 | -0.032 | -1.26136E-04 | 2.69606E-06 | -1.3935E-07 | 3.13608E-09 |
| 20 | 0 | 1.0301E-04 | 3.29169E-06 | -1.78718E-07 | 3.94998E-09 |
| 28 | 0 | 2.46999E-04 | 8.12665E-07 | 5.14242E-08 | -1.38334E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.44 | mm | 0.0258 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 20.09 | mm | 0.0804 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 62.36 | mm | 0.249 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
