# Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.11 to 4.94

- lens: US7477457B2/example-2
- source: US7477457B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 24.29
- f_number: 3.11 to 4.94
- half_field_deg: 40.07 to 8.81
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 5.06 to
24.29 mm at f/3.11 to 4.94, with a half field of 40.07 to 8.81 degrees. The table gives 3 positions.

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
| 1 | 5.06 | 3.11 | 40.07 | 0.73 | 10.87 | 2.77 | 2.86 |
| 2 | 12.01 | 4.54 | 17.7 | 4.73 | 3.73 | 8.48 | 3.06 |
| 3 | 24.29 | 4.94 | 8.81 | 13.26 | 0.66 | 10.09 | 2.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.279 | 0.8 | 1.92286 / 18.9 | element 1 |
| 2 | 16.155 | 0.18 | air |  |
| 3 | 17.729 | 3.05 | 1.85719 / 43.01 | element 2 |
| 4 | 577.289 | d4 | air |  |
| 5 | -57.796 | 0.8 | 1.83481 / 42.71 | element 3, asphere |
| 6 | 5.963 | 2.79 | air | asphere |
| 7 | -136.071 | 1.78 | 1.94595 / 17.98 | element 4 |
| 8 | -16.198 | 0.09 | air |  |
| 9 | -14.697 | 0.68 | 1.83481 / 42.71 | element 5 |
| 10 | -44.81 | d10 | air | asphere |
| 11 | infinity | 0.1 | air | stop |
| 12 | 5.548 | 2.7 | 1.58913 / 61.14 | element 6, asphere |
| 13 | -10.984 | 0.1 | air | asphere |
| 14 | 5.51 | 1.36 | 1.59201 / 67.02 | element 7 |
| 15 | 13.333 | 0.8 | 2.00069 / 25.46 | element 8 |
| 16 | 3.476 | d16 | air |  |
| 17 | 19.243 | 2.07 | 1.7433 / 49.33 | element 9, asphere |
| 18 | -28.285 | d18 | air |  |
| 19 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 5.36 | 1.91532E-04 | -6.16585E-06 | 9.93129E-08 | -6.19551E-10 |
| 6 | 5.36 | 8.5678E-05 | 2.37196E-05 | -1.32112E-06 | 1.29769E-08 |
| 10 | 5.36 | -2.35672E-04 | -2.32986E-06 | 3.46565E-08 | 3.3887E-07 |
| 12 | 0 | -9.12531E-04 | -2.10029E-06 | -2.33162E-06 | 3.3887E-07 |
| 13 | 0 | 5.13813E-04 | 9.307E-06 | -3.76459E-06 | 5.2084E-07 |
| 17 | 0 | 1.5524E-05 | 1.05486E-05 | -3.44689E-07 | 5.43477E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 12.01 | mm | 0.048 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 24.29 | mm | 0.0972 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
