# Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.1 to 4.91

- lens: US7477457B2/example-1
- source: US7477457B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 24.29
- f_number: 3.1 to 4.91
- half_field_deg: 40.07 to 8.82
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 5.06 to
24.29 mm at f/3.1 to 4.91, with a half field of 40.07 to 8.82 degrees. The table gives 3 positions.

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
| 1 | 5.06 | 3.1 | 40.07 | 0.73 | 10.82 | 2.75 | 2.83 |
| 2 | 12.01 | 4.58 | 17.735 | 4.49 | 3.67 | 8.58 | 3.05 |
| 3 | 24.29 | 4.91 | 8.82 | 13.26 | 0.68 | 9.99 | 2.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.996 | 0.8 | 1.92286 / 18.9 | element 1 |
| 2 | 15.394 | 0.26 | air |  |
| 3 | 17.278 | 3.11 | 1.76802 / 49.24 | element 2 |
| 4 | 534.344 | d4 | air |  |
| 5 | -58.703 | 0.82 | 1.883 / 40.76 | element 3, asphere |
| 6 | 5.969 | 2.65 | air | asphere |
| 7 | -431.058 | 1.95 | 2.0017 / 20.64 | element 4 |
| 8 | -14.597 | 0.07 | air |  |
| 9 | -13.708 | 0.67 | 1.816 / 46.62 | element 5 |
| 10 | -67.948 | d10 | air | asphere |
| 11 | infinity | 0.1 | air | stop |
| 12 | 5.491 | 2.7 | 1.58913 / 61.14 | element 6, asphere |
| 13 | -11.075 | 0.1 | air | asphere |
| 14 | 5.503 | 1.38 | 1.59201 / 67.02 | element 7 |
| 15 | 13.913 | 0.8 | 2.00069 / 25.46 | element 8 |
| 16 | 3.463 | d16 | air |  |
| 17 | 19.919 | 2.07 | 1.7433 / 49.33 | element 9, asphere |
| 18 | -25.922 | d18 | air |  |
| 19 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 1.99104E-04 | -8.59909E-06 | 2.01071E-07 | -1.73584E-09 |
| 6 | 0 | 7.61962E-05 | 2.30339E-05 | -1.98717E-06 | 4.99512E-08 |
| 10 | 10.849 | -2.64668E-04 | -1.16671E-06 | -1.29451E-07 | 0 |
| 12 | 0 | -9.20803E-04 | 7.90503E-06 | -4.58612E-06 | 5.46733E-07 |
| 13 | 0 | 5.31169E-04 | 2.85804E-05 | -8.58478E-06 | 9.90563E-07 |
| 17 | 0 | -2.0664E-06 | 1.19043E-05 | -4.13589E-07 | 6.77582E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 12.01 | mm | 0.048 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 24.29 | mm | 0.0972 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
