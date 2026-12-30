# Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.08 to 4.91

- lens: US7477457B2/example-16
- source: US7477457B2
- example: Example 16, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 24.29
- f_number: 3.08 to 4.91
- half_field_deg: 40.165 to 8.83
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 5.06 to
24.29 mm at f/3.08 to 4.91, with a half field of 40.165 to 8.83 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d3 | d9 | d12 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 3.08 | 40.165 | 0.74 | 10.94 | 0.16 | 2.75 | 2.7 |
| 2 | 12.01 | 4.93 | 18.055 | 1 | 3.05 | 0.57 | 9.3 | 3 |
| 3 | 24.29 | 4.91 | 8.83 | 13.34 | 0.89 | 0.55 | 9.26 | 2.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.193 | 0.81 | 1.94595 / 17.98 | element 1 |
| 2 | 15.192 | 3.09 | 1.83481 / 42.71 | element 2 |
| 3 | 81.748 | d3 | air |  |
| 4 | -603.712 | 0.82 | 1.883 / 40.76 | element 3, asphere |
| 5 | 5.982 | 2.78 | air | asphere |
| 6 | -237.176 | 1.71 | 2.10227 / 17.1 | element 4 |
| 7 | -18.101 | 0.09 | air |  |
| 8 | -15.997 | 0.8 | 1.883 / 40.76 | element 5 |
| 9 | -168.381 | d9 | air | asphere |
| 10 | infinity | 0.1 | air | stop |
| 11 | 5.812 | 2.7 | 1.58913 / 61.14 | element 6, asphere |
| 12 | -10.295 | d12 | air | asphere |
| 13 | 5.387 | 1.54 | 1.59201 / 67.02 | element 7 |
| 14 | 19.283 | 0.8 | 2.00069 / 25.46 | element 8 |
| 15 | 3.554 | d15 | air |  |
| 16 | 24.991 | 2.07 | 1.7433 / 49.33 | element 9, asphere |
| 17 | -19.483 | d17 | air |  |
| 18 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.2197E-04 | -1.08084E-06 | -1.146E-08 | 1.97222E-10 |
| 5 | 0 | 1.75555E-04 | 2.16172E-05 | -8.70023E-07 | 1.24313E-08 |
| 9 | 410.383 | -2.79644E-04 | 4.80703E-06 | -2.06609E-07 | 0 |
| 11 | 0 | -8.72572E-04 | 1.99478E-05 | -4.51334E-06 | 5.24324E-07 |
| 12 | 0 | 5.50797E-04 | 2.74834E-05 | -6.5219E-06 | 7.69571E-07 |
| 16 | 0 | 1.78974E-05 | 7.85039E-06 | -2.65852E-07 | 4.28825E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | lens table of Example 16 in text.md |
| f_2 | focal length | position 2 | 12.01 | mm | 0.048 | printed | lens table of Example 16 in text.md |
| f_3 | focal length | position 3 | 24.29 | mm | 0.0972 | printed | lens table of Example 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
