# Zoom lens, 8 elements, 6.61 to 31.79 mm, f/3.86 to 6.02

- lens: US8049970B2/example-8
- source: US8049970B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.61 to 31.79
- f_number: 3.86 to 6.02
- half_field_deg: 30.935 to 6.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olmpus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 8 elements and 5 aspheric surfaces. The focal length is 6.61 to
31.79 mm at f/3.86 to 6.02, with a half field of 30.935 to 6.79 degrees. The table gives 3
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
| 1 | 6.61 | 3.86 | 30.935 | 0.99 | 12 | 4.59 | 3.48 |
| 2 | 14.3 | 5 | 14.705 | 6.71 | 6.59 | 9.66 | 3.09 |
| 3 | 31.79 | 6.02 | 6.79 | 12.32 | 1.53 | 13.87 | 3.26 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.475 | 0.8 | 1.84666 / 23.78 | element 1 |
| 2 | 12.659 | 0.32 | air |  |
| 3 | 13.341 | 3 | 1.72916 / 54.68 | element 2 |
| 4 | 371.472 | d4 | air |  |
| 5 | -27.809 | 1.04 | 1.883 / 40.76 | element 3, asphere |
| 6 | 5.1 | 1.59 | air | asphere |
| 7 | 8.182 | 2.16 | 1.92286 / 18.9 | element 4 |
| 8 | 17.957 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 5.153 | 2.14 | 1.58313 / 59.38 | element 5, asphere |
| 11 | -14.137 | 0.1 | air | asphere |
| 12 | 13.221 | 1.41 | 1.6968 / 55.53 | element 6 |
| 13 | -13.221 | 0.84 | 1.68893 / 31.07 | element 7 |
| 14 | 4.132 | d14 | air |  |
| 15 | 12.698 | 2.41 | 1.52542 / 55.78 | element 8, asphere |
| 16 | -41.598 | d16 | air |  |
| 17 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0.089 | 7.84324E-04 | -2.58647E-05 | 4.69773E-07 | -3.86741E-09 |
| 6 | -0.296 | 4.61731E-04 | 1.27444E-05 | -1.82774E-06 | 1.38991E-08 |
| 10 | -0.166 | -4.27647E-04 | 5.55642E-05 | 2.56242E-07 | 8.50934E-07 |
| 11 | 0 | 1.04412E-03 | 7.86314E-05 | 1.87805E-06 | 1.26639E-06 |
| 15 | -1.49 | 5.63156E-05 | 6.88079E-06 | -2.59002E-07 | 4.35421E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.61 | mm | 0.0264 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 14.3 | mm | 0.0572 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 31.79 | mm | 0.127 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
