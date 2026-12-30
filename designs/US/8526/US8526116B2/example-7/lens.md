# Zoom lens, 13 elements, 5 to 48.1 mm, f/3.94 to 6.86

- lens: US8526116B2/example-7
- source: US8526116B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 48.1
- f_number: 3.94 to 6.86
- half_field_deg: 39.93 to 4.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens with bent optical path and image
pickup apparatus using the same". It has 13 elements and 9 aspheric surfaces. The focal length is 5
to 48.1 mm at f/3.94 to 6.86, with a half field of 39.93 to 4.67 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d14 | d15 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5 | 3.94 | 39.93 | 0.5 | 13.78 | 5.94 | 8.09 | 1.4 |
| 2 | 14.49 | 5.78 | 15.025 | 7.05 | 7.23 | 2.21 | 9.94 | 3.29 |
| 3 | 48.1 | 6.86 | 4.675 | 13.51 | 0.78 | 0.93 | 3.57 | 10.94 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -42.881 | 0.6 | 1.91082 / 35.25 | element 1 |
| 2 | 24.081 | 1.37 | air |  |
| 3 | infinity | 12.5 | 1.90366 / 31.32 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 34.329 | 2.53 | 1.4971 / 81.56 | element 2, asphere |
| 6 | -17.897 | 0.2 | air | asphere |
| 7 | 13.249 | 2.21 | 1.497 / 81.61 | element 3 |
| 8 | -286.719 | d8 | air |  |
| 9 | 57.052 | 0.45 | 1.8061 / 40.88 | element 4, asphere |
| 10 | 4.18 | 2.56 | air | asphere |
| 11 | -8.766 | 0.4 | 1.7725 / 49.6 | element 5 |
| 12 | -21.921 | 0.2 | air |  |
| 13 | 19.245 | 1.29 | 1.92286 / 20.88 | element 6 |
| 14 | -35.971 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 6.83 | 2.05 | 1.58313 / 59.38 | element 7, asphere |
| 17 | 30.554 | 0.2 | air | asphere |
| 18 | 8.801 | 2.48 | 1.51633 / 64.14 | element 8 |
| 19 | -6.508 | 0.4 | 1.7725 / 49.6 | element 9 |
| 20 | 41.847 | 0.75 | air |  |
| 21 | 16.971 | 0.4 | 1.91082 / 35.25 | element 10 |
| 22 | 5.069 | 2.49 | 1.4971 / 81.56 | element 11 |
| 23 | -13.422 | d23 | air | asphere |
| 24 | -11.405 | 0.4 | 1.883 / 40.76 | element 12 |
| 25 | 38.665 | d25 | air |  |
| 26 | 30 | 2.08 | 1.53071 / 55.69 | element 13 |
| 27 | -10.549 | 0.6 | air | asphere |
| 28 | infinity | 0.3 | 1.51633 / 64.14 | asphere |
| 29 | infinity | 0.4 | air |  |
| 30 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -5.0431E-05 | -2.44765E-07 | 2.47491E-10 |
| 6 | 0 | 1.98396E-06 | -2.57276E-07 | -6.27553E-10 |
| 9 | 0 | -3.72445E-04 | -9.80828E-06 | 5.60749E-07 |
| 10 | 0 | -1.35287E-03 | -4.86456E-05 | -3.70033E-06 |
| 16 | 0 | -4.58767E-05 | 1.66566E-06 | -1.18212E-07 |
| 17 | 0 | -9.44377E-05 | -3.59387E-06 | -4.66235E-07 |
| 23 | 0 | 8.21514E-04 | 8.38794E-06 | 2.1961E-06 |
| 27 | 0 | -1.72418E-05 | 7.65004E-05 | -3.48336E-06 |
| 28 | 0 | -8.94023E-04 | 9.6444E-05 | -3.77249E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 14.49 | mm | 0.058 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 48.1 | mm | 0.192 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
