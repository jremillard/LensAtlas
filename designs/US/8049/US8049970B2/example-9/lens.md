# Zoom lens, 8 elements, 6.62 to 31.64 mm, f/3.82 to 6

- lens: US8049970B2/example-9
- source: US8049970B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.62 to 31.64
- f_number: 3.82 to 6
- half_field_deg: 31.485 to 6.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olmpus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 8 elements and 5 aspheric surfaces. The focal length is 6.62 to
31.64 mm at f/3.82 to 6, with a half field of 31.485 to 6.77 degrees. The table gives 3 positions.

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
| 1 | 6.62 | 3.82 | 31.485 | 1.12 | 12.66 | 5.19 | 3.03 |
| 2 | 14.41 | 4.77 | 14.55 | 7.18 | 6.25 | 8.85 | 3.59 |
| 3 | 31.64 | 6 | 6.77 | 12.54 | 1.55 | 14.31 | 3.19 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.613 | 0.83 | 2.0017 / 20.64 | element 1 |
| 2 | 14.132 | 0.32 | air |  |
| 3 | 15.458 | 3 | 1.72916 / 54.68 | element 2 |
| 4 | -7762.115 | d4 | air |  |
| 5 | -19.9 | 1 | 1.80495 / 40.9 | element 3, asphere |
| 6 | 4.735 | 1.32 | air | asphere |
| 7 | 7.926 | 2.25 | 2.0017 / 20.64 | element 4 |
| 8 | 18.204 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 5.243 | 2.14 | 1.58313 / 59.38 | element 5, asphere |
| 11 | -14.423 | 0.1 | air | asphere |
| 12 | 13.297 | 1.41 | 1.6968 / 55.53 | element 6 |
| 13 | -13.297 | 0.84 | 1.68893 / 31.07 | element 7 |
| 14 | 4.302 | d14 | air |  |
| 15 | 12.62 | 2.32 | 1.52542 / 55.78 | element 8, asphere |
| 16 | -41.64 | d16 | air |  |
| 17 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.48 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0.089 | 7.68359E-04 | -2.74885E-05 | 5.0516E-07 | -3.51817E-09 |
| 6 | -0.296 | 2.06227E-04 | 1.05145E-05 | -3.20724E-06 | 5.51277E-08 |
| 10 | -0.166 | -3.57087E-04 | 6.29255E-05 | -2.028E-07 | 1.01728E-06 |
| 11 | 0 | 1.0771E-03 | 7.69622E-05 | 3.07399E-06 | 1.50112E-06 |
| 15 | -1.49 | 5.63156E-05 | 3.25061E-06 | -1.24032E-07 | 2.58656E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.62 | mm | 0.0265 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 14.41 | mm | 0.0576 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 31.64 | mm | 0.127 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
