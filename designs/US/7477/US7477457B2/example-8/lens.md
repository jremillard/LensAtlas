# Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.03 to 4.73

- lens: US7477457B2/example-8
- source: US7477457B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 24.29
- f_number: 3.03 to 4.73
- half_field_deg: 40.08 to 8.795
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 5.06 to
24.29 mm at f/3.03 to 4.73, with a half field of 40.08 to 8.795 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 3.03 | 40.08 | 0.72 | 10.82 | 2.75 | 2.86 |
| 2 | 12.01 | 4.45 | 17.635 | 5.02 | 3.84 | 8.31 | 3.04 |
| 3 | 24.29 | 4.73 | 8.795 | 13.27 | 0.72 | 9.95 | 2.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.572 | 0.81 | 1.94595 / 17.98 | element 1 |
| 2 | 16.325 | 0.19 | air |  |
| 3 | 17.924 | 3.08 | 1.883 / 40.76 | element 2 |
| 4 | 481.04 | d4 | air |  |
| 5 | -63.672 | 0.82 | 1.883 / 40.76 | element 3, asphere |
| 6 | 6.059 | 2.72 | air | asphere |
| 7 | -238.294 | 1.87 | 2.10227 / 17.1 | element 4 |
| 8 | -19.462 | 0.8 | 1.883 / 40.76 | element 5 |
| 9 | -90.854 | d9 | air | asphere |
| 10 | infinity | 0.1 | air | stop |
| 11 | 5.548 | 2.7 | 1.58913 / 61.14 | element 6, asphere |
| 12 | -11.217 | 0.1 | air | asphere |
| 13 | 5.502 | 1.39 | 1.59201 / 67.02 | element 7 |
| 14 | 13.285 | 0.8 | 2.00069 / 25.46 | element 8 |
| 15 | 3.476 | d15 | air |  |
| 16 | 19.903 | 2.07 | 1.7433 / 49.33 | element 9, asphere |
| 17 | -26.017 | d17 | air |  |
| 18 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 2.11173E-04 | -8.21005E-06 | 1.62208E-07 | -1.25817E-09 |
| 6 | 0 | 1.5526E-04 | 2.35459E-05 | -1.47843E-06 | 2.4034E-08 |
| 9 | 13.988 | -2.46764E-04 | -3.00682E-06 | 1.43307E-08 | 0 |
| 11 | 0 | -8.70152E-04 | 2.07452E-06 | -2.51898E-06 | 3.5205E-07 |
| 12 | 0 | 5.43211E-04 | 1.77046E-05 | -4.53251E-06 | 5.84184E-07 |
| 16 | 0 | 1.55829E-05 | 1.00684E-05 | -3.25292E-07 | 5.11814E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 12.01 | mm | 0.048 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 24.29 | mm | 0.0972 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
