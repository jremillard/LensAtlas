# Zoom lens, 8 elements, 6.81 to 32.71 mm, f/3.28 to 5.02

- lens: US7764439B2/lens-table-1
- source: US7764439B2
- example: Lens table 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.81 to 32.71
- f_number: 3.28 to 5.02
- half_field_deg: 30.87 to 6.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 8 elements and 6 aspheric surfaces. The focal length is 6.81 to 32.71 mm at
f/3.28 to 5.02, with a half field of 30.87 to 6.38 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 8 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d7 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 6.81 | 3.28 | 30.87 | 0.52 | 11.86 | 1.04 | 2.56 |
| 2 | 10.55 | 3.67 | 19.36 | 3.33 | 7.91 | 1.79 | 3.39 |
| 3 | 16.87 | 4.12 | 12.335 | 6.33 | 4.54 | 3.23 | 4.06 |
| 4 | 22.98 | 4.34 | 9.05 | 8.82 | 3.15 | 5.17 | 3.11 |
| 5 | 32.71 | 5.02 | 6.385 | 10.18 | 1.2 | 8.53 | 2.05 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.223 | 0.9 | 1.84666 / 23.78 | element 1 |
| 2 | 14.176 | 3.3 | 1.497 / 81.54 | element 2 |
| 3 | -35.953 | d3 | air | asphere |
| 4 | -38.557 | 0.9 | 1.8061 / 40.88 | element 3, asphere |
| 5 | 4.58 | 1.29 | air | asphere |
| 6 | 7.019 | 1.84 | 1.92286 / 20.88 | element 4 |
| 7 | 12.526 | d7 | air |  |
| 8 | infinity | 0.1 | air | stop |
| 9 | 4.493 | 4.3 | 1.7775 / 44.61 | element 5 |
| 10 | -4.86 | 1 | 1.85147 / 25.34 | element 6 |
| 11 | 10.916 | 0.92 | air | asphere |
| 12 | 20.071 | 1.2 | 1.883 / 40.7 | element 7 |
| 13 | 7.295 | d13 | air | asphere |
| 14 | 9.191 | 2.4 | 1.60696 / 34.07 | element 8, asphere |
| 15 | -71.206 | d15 | air |  |
| 16 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.49833E-05 | 3.98834E-08 | -1.82376E-09 | 0 |
| 4 | 0 | -6.79627E-04 | 3.88489E-05 | -9.82633E-07 | 0 |
| 5 | -0.189 | -1.20535E-03 | -5.1887E-06 | 2.25356E-06 | 0 |
| 11 | 0 | 5.36678E-03 | 4.09335E-04 | 4.72834E-05 | 0 |
| 13 | 0 | -5.3608E-04 | -2.27156E-04 | 2.87891E-05 | -3.15985E-06 |
| 14 | -2.346 | 4.5887E-04 | -5.48752E-06 | 1.83974E-07 | -1.85925E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.81 | mm | 0.0272 | printed | lens table of Lens table 1 in text.md |
| f_2 | focal length | position 2 | 10.55 | mm | 0.0422 | printed | lens table of Lens table 1 in text.md |
| f_3 | focal length | position 3 | 16.87 | mm | 0.0675 | printed | lens table of Lens table 1 in text.md |
| f_4 | focal length | position 4 | 22.98 | mm | 0.0919 | printed | lens table of Lens table 1 in text.md |
| f_5 | focal length | position 5 | 32.71 | mm | 0.131 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
