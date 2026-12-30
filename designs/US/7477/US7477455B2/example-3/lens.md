# Zoom lens, 8 elements, 5.06 to 24.27 mm, f/3.4 to 5.05

- lens: US7477455B2/example-3
- source: US7477455B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 24.27
- f_number: 3.4 to 5.05
- half_field_deg: 40.38 to 8.74
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus". It has 8 elements and 6 aspheric surfaces. The focal length is 5.06 to 24.27 mm at f/3.4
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
| 1 | 5.06 | 3.4 | 40.38 | 0.67 | 12.77 | 2.83 | 2.62 |
| 2 | 11.93 | 4.98 | 17.94 | 4.54 | 4.58 | 8.28 | 3.08 |
| 3 | 24.27 | 5.05 | 8.74 | 15.84 | 1.31 | 8.63 | 2.92 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.096 | 0.8 | 2.0017 / 20.64 | element 1 |
| 2 | 36.64 | 0.1 | air |  |
| 3 | 23.265 | 2.68 | 1.76802 / 49.24 | element 2 |
| 4 | -65.988 | d4 | air | asphere |
| 5 | -20.758 | 0.87 | 1.883 / 40.76 | element 3, asphere |
| 6 | 5.946 | 2 | air | asphere |
| 7 | 13.375 | 1.88 | 2.10227 / 17.1 | element 4 |
| 8 | 42 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 4.646 | 2.61 | 1.58913 / 61.14 | element 5, asphere |
| 11 | -14.474 | 0.1 | air | asphere |
| 12 | 6.683 | 1.31 | 1.6779 / 50.72 | element 6 |
| 13 | 34.534 | 0.8 | 2.00069 / 25.46 | element 7 |
| 14 | 3.633 | d14 | air |  |
| 15 | 14.262 | 2.07 | 1.7433 / 49.33 | element 8, asphere |
| 16 | -68.293 | d16 | air |  |
| 17 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.39994E-05 | 4.3111E-08 | -9.73594E-10 | 5.44916E-12 |
| 5 | 0.005 | 3.78537E-04 | -5.56165E-06 | 2.61919E-08 | 2.68069E-10 |
| 6 | -0.124 | -2.24793E-04 | 1.51367E-05 | -1.22207E-06 | 1.37423E-08 |
| 10 | -0.078 | -3.99703E-04 | 3.77334E-05 | 3.98996E-06 | 7.399E-07 |
| 11 | 0 | 1.7395E-03 | 8.20306E-05 | 9.91441E-06 | 1.46222E-06 |
| 15 | 0 | -6.90526E-05 | 2.21932E-05 | -9.10533E-07 | 1.48759E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 11.93 | mm | 0.0477 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 24.27 | mm | 0.0971 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
