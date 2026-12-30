# Zoom lens, 8 elements, 5.06 to 24.3 mm, f/3.38 to 5.05

- lens: US7477455B2/example-2
- source: US7477455B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 24.3
- f_number: 3.38 to 5.05
- half_field_deg: 40.11 to 8.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus". It has 8 elements and 6 aspheric surfaces. The focal length is 5.06 to 24.3 mm at f/3.38
to 5.05. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 3.38 | 40.11 | 0.67 | 12.79 | 2.79 | 2.63 |
| 2 | 12.03 | 4.95 | 17.75 | 4.59 | 4.54 | 8.12 | 3.11 |
| 3 | 24.3 | 5.05 | 8.71 | 15.71 | 1.39 | 8.57 | 2.92 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.175 | 0.8 | 2.0017 / 20.64 | element 1 |
| 2 | 30.238 | 0.1 | air |  |
| 3 | 22.683 | 2.74 | 1.76802 / 49.24 | element 2 |
| 4 | -70.003 | d4 | air | asphere |
| 5 | -21.636 | 0.87 | 1.83481 / 42.71 | element 3, asphere |
| 6 | 5.619 | 2.02 | air | asphere |
| 7 | 11.015 | 2.12 | 1.94595 / 17.98 | element 4 |
| 8 | 28.744 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 4.673 | 2.61 | 1.58913 / 61.14 | element 5, asphere |
| 11 | -14.486 | 0.1 | air | asphere |
| 12 | 6.566 | 1.3 | 1.6779 / 50.72 | element 6 |
| 13 | 28.591 | 0.8 | 2.00069 / 25.46 | element 7 |
| 14 | 3.627 | d14 | air |  |
| 15 | 13.996 | 2.07 | 1.7433 / 49.33 | element 8, asphere |
| 16 | -127.391 | d16 | air |  |
| 17 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.2084E-05 | 7.76197E-08 | -1.68487E-09 | -1.05563E-11 |
| 5 | 0.004 | 4.00902E-04 | -7.4687E-06 | 7.98424E-08 | -2.55494E-10 |
| 6 | -0.119 | -1.83831E-04 | 1.2746E-05 | -1.17445E-06 | 9.45337E-09 |
| 10 | -0.08 | -3.6441E-04 | 3.88128E-05 | 3.87823E-06 | 7.28414E-07 |
| 11 | 0 | 1.77598E-03 | 8.31238E-05 | 9.04999E-06 | 1.61068E-06 |
| 15 | 0 | -4.62486E-05 | 2.50668E-05 | -1.31854E-06 | 2.85912E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 12.03 | mm | 0.0481 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 24.3 | mm | 0.0972 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
