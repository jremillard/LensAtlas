# Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.11 to 4.92

- lens: US7477457B2/example-3
- source: US7477457B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 24.29
- f_number: 3.11 to 4.92
- half_field_deg: 40.08 to 8.81
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 5.06 to
24.29 mm at f/3.11 to 4.92, with a half field of 40.08 to 8.81 degrees. The table gives 3 positions.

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
| 1 | 5.06 | 3.11 | 40.08 | 0.73 | 10.93 | 2.76 | 2.84 |
| 2 | 12.01 | 4.62 | 17.775 | 4.28 | 3.71 | 8.74 | 3.04 |
| 3 | 24.29 | 4.92 | 8.81 | 13.31 | 0.72 | 9.98 | 2.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.343 | 0.8 | 1.92286 / 18.9 | element 1 |
| 2 | 16.189 | 0.16 | air |  |
| 3 | 17.639 | 3.05 | 1.883 / 40.76 | element 2 |
| 4 | 598.304 | d4 | air |  |
| 5 | -58.725 | 0.82 | 1.883 / 40.76 | element 3, asphere |
| 6 | 6.041 | 2.6 | air | asphere |
| 7 | 407.018 | 2.01 | 2.0017 / 20.64 | element 4 |
| 8 | -14.787 | 0.08 | air |  |
| 9 | -13.762 | 0.68 | 1.83481 / 42.71 | element 5 |
| 10 | -88.096 | d10 | air | asphere |
| 11 | infinity | 0.1 | air | stop |
| 12 | 5.462 | 2.7 | 1.58913 / 61.14 | element 6, asphere |
| 13 | -11.013 | 0.1 | air | asphere |
| 14 | 5.53 | 1.36 | 1.59201 / 67.02 | element 7 |
| 15 | 13.426 | 0.8 | 2.00069 / 25.46 | element 8 |
| 16 | 3.443 | d16 | air |  |
| 17 | 19.462 | 2.07 | 1.7433 / 49.33 | element 9, asphere |
| 18 | -27.222 | d18 | air |  |
| 19 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 1.78466E-04 | -8.17272E-06 | 2.01295E-07 | -1.77746E-09 |
| 6 | 0 | 5.13913E-05 | 2.24397E-05 | -1.94651E-06 | 5.11678E-08 |
| 10 | 11.427 | -2.56902E-04 | -1.57604E-06 | -1.15551E-07 | 0 |
| 12 | 0 | -9.39293E-04 | -5.83997E-06 | -2.22901E-06 | 3.45022E-07 |
| 13 | 0 | 5.38804E-04 | 3.49744E-06 | -2.93189E-06 | 4.7455E-07 |
| 17 | 0 | 2.27544E-05 | 1.04163E-05 | -3.36814E-07 | 5.32127E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 12.01 | mm | 0.048 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 24.29 | mm | 0.0972 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
