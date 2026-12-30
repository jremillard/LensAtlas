# Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.34 to 5.04

- lens: US7477455B2/example-7
- source: US7477455B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 24.29
- f_number: 3.34 to 5.04
- half_field_deg: 39.845 to 8.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus". It has 9 elements and 6 aspheric surfaces. The focal length is 5.06 to 24.29 mm at
f/3.34 to 5.04, with a half field of 39.845 to 8.79 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 3.34 | 39.845 | 0.41 | 12 | 2.67 | 2.71 |
| 2 | 12 | 4.73 | 17.65 | 5.31 | 4.59 | 7.62 | 3.01 |
| 3 | 24.29 | 5.04 | 8.79 | 13.44 | 0.99 | 8.82 | 2.94 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.788 | 0.8 | 2.0017 / 20.64 | element 1 |
| 2 | 34.719 | 0.1 | air |  |
| 3 | 22.922 | 3.35 | 1.76802 / 49.24 | element 2 |
| 4 | -51.39 | d4 | air | asphere |
| 5 | -20.901 | 0.79 | 1.816 / 46.62 | element 3, asphere |
| 6 | 10.215 | 2.15 | air | asphere |
| 7 | 63.089 | 0.63 | 1.883 / 40.76 | element 4 |
| 8 | 8.978 | 0.91 | air |  |
| 9 | 11.325 | 2.43 | 1.92286 / 20.88 | element 5 |
| 10 | 82.634 | d10 | air |  |
| 11 | infinity | 0.1 | air | stop |
| 12 | 4.654 | 2.7 | 1.58913 / 61.14 | element 6, asphere |
| 13 | -15.636 | 0.1 | air | asphere |
| 14 | 5.506 | 1.38 | 1.58913 / 61.14 | element 7 |
| 15 | 18.812 | 0.8 | 2.00069 / 25.46 | element 8 |
| 16 | 3.248 | d16 | air |  |
| 17 | 17.62 | 2.07 | 1.7433 / 49.33 | element 9, asphere |
| 18 | -29.17 | d18 | air |  |
| 19 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.92762E-05 | 2.7776E-08 | -9.15888E-10 | 5.47248E-12 |
| 5 | 0 | 5.12256E-04 | -8.09209E-06 | 5.44024E-08 | -6.67324E-12 |
| 6 | 0 | 1.91988E-04 | 2.22338E-05 | -1.14828E-06 | 1.57738E-08 |
| 12 | 0 | -5.54571E-04 | 8.24357E-06 | 6.09385E-06 | 2.87293E-08 |
| 13 | 0 | 1.50568E-03 | 4.5647E-05 | 1.7779E-05 | -7.2883E-07 |
| 17 | 0 | 1.37155E-05 | 2.72491E-05 | -1.36332E-06 | 2.65001E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 24.29 | mm | 0.0972 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
