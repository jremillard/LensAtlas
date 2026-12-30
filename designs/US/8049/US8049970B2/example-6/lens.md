# Zoom lens, 8 elements, 6.61 to 31.69 mm, f/3.83 to 5.95

- lens: US8049970B2/example-6
- source: US8049970B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.61 to 31.69
- f_number: 3.83 to 5.95
- half_field_deg: 31.38 to 6.785
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olmpus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 8 elements and 5 aspheric surfaces. The focal length is 6.61 to
31.69 mm at f/3.83 to 5.95, with a half field of 31.38 to 6.785 degrees. The table gives 3
positions.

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
| 1 | 6.61 | 3.83 | 31.38 | 1.12 | 12.14 | 5.12 | 3.12 |
| 2 | 14.33 | 4.74 | 14.67 | 7.07 | 6.2 | 8.73 | 3.64 |
| 3 | 31.69 | 5.95 | 6.785 | 12.08 | 1.56 | 14.2 | 3.25 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.291 | 0.8 | 1.92286 / 18.9 | element 1 |
| 2 | 13.295 | 0.32 | air |  |
| 3 | 14.516 | 3 | 1.72916 / 54.68 | element 2 |
| 4 | 303.29 | d4 | air |  |
| 5 | -21.32 | 1 | 1.80495 / 40.9 | element 3, asphere |
| 6 | 4.685 | 1.5 | air | asphere |
| 7 | 7.818 | 2.16 | 1.92286 / 18.9 | element 4 |
| 8 | 17.094 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 5.201 | 2.14 | 1.58313 / 59.38 | element 5, asphere |
| 11 | -15.241 | 0.1 | air | asphere |
| 12 | 12.714 | 1.41 | 1.6968 / 55.53 | element 6 |
| 13 | -12.714 | 0.84 | 1.68893 / 31.07 | element 7 |
| 14 | 4.262 | d14 | air |  |
| 15 | 12.25 | 2.42 | 1.52542 / 55.78 | element 8, asphere |
| 16 | -41.64 | d16 | air |  |
| 17 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.49 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0.089 | 8.88562E-04 | -3.61869E-05 | 7.8329E-07 | -6.76838E-09 |
| 6 | -0.296 | 3.53825E-04 | 9.08035E-06 | -3.61053E-06 | 7.27912E-08 |
| 10 | -0.166 | -3.20762E-04 | 6.33467E-05 | 7.37339E-07 | 9.18568E-07 |
| 11 | 0 | 1.10693E-03 | 8.64868E-05 | 2.95171E-06 | 1.47136E-06 |
| 15 | -1.49 | 5.63156E-05 | 4.10541E-06 | -1.71153E-07 | 3.86818E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.61 | mm | 0.0264 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 14.33 | mm | 0.0573 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 31.69 | mm | 0.127 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
