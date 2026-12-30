# Projection zoom lens, 18 elements, 37.25 to 44.72 mm, f/2.39 to 2.6

- lens: US9740086B2/example-3
- source: US9740086B2
- example: Example 3, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 37.25 to 44.72
- f_number: 2.39 to 2.6
- half_field_deg: 41.8 to 36.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Wide field angle projection system and
projection-type image display apparatus". It has 18 elements with 2 aspheric surfaces. The focal
length is 37.25 to 44.72 mm at f/2.39 to 2.6, with a half field of 41.8 to 36.7 degrees. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 | d17 | d21 | d29 | d35 | object distance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 37.25 | 2.39 | 41.8 | 12.552 | 11.152 | 107.537 | 17.19 | 13.775 | 0.8 | 22.697 | 3900 |
| 2 | 44.72 | 2.6 | 36.7 | 12.552 | 11.199 | 70.206 | 30.394 | 14.967 | 3.784 | 42.6 | 3900 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 297.83 | 10.38 | 1.51633 / 64.1 |  |
| 2 | 663.962 | 0.3 | air |  |
| 3 | 108.947 | 5 | 1.53116 / 56.0 | asphere |
| 4 | 73.023 | d4 | air | asphere |
| 5 | 92.52 | 4 | 1.84666 / 23.8 |  |
| 6 | 48.907 | 26.925 | air |  |
| 7 | -787.282 | 3.5 | 1.618 / 63.4 |  |
| 8 | 83.701 | 19.151 | air |  |
| 9 | -90.457 | 5 | 1.437 / 95.1 |  |
| 10 | 337.199 | d10 | air |  |
| 11 | -161.908 | 4.209 | 1.84666 / 23.8 |  |
| 12 | -130.19 | 1 | air |  |
| 13 | 163.938 | 18.583 | 1.60342 / 38.0 |  |
| 14 | -157.341 | d14 | air |  |
| 15 | infinity | 33.165 | air | stop |
| 16 | 110.404 | 12.371 | 1.69895 / 30.1 |  |
| 17 | 283.989 | d17 | air |  |
| 18 | 115.391 | 6.84 | 1.48749 / 70.2 |  |
| 19 | -622.821 | 11.851 | air |  |
| 20 | 84.293 | 2 | 1.497 / 81.5 |  |
| 21 | 53.174 | d21 | air |  |
| 22 | -62.455 | 2.6 | 1.90366 / 31.3 |  |
| 23 | 452.216 | 0.697 | air |  |
| 24 | 189.917 | 11.698 | 1.8061 / 33.3 |  |
| 25 | -87.632 | 0.3 | air |  |
| 26 | 1539.784 | 12.958 | 1.497 / 81.5 |  |
| 27 | -53.178 | 2.36 | air |  |
| 28 | -48.798 | 2 | 1.8061 / 33.3 |  |
| 29 | -87.5 | d29 | air |  |
| 30 | 164.109 | 15.195 | 1.437 / 95.1 |  |
| 31 | -68.983 | 0.2 | air |  |
| 32 | -87.051 | 2.8 | 1.8061 / 33.3 |  |
| 33 | 94.468 | 1.804 | air |  |
| 34 | 103.824 | 14.163 | 1.437 / 95.1 |  |
| 35 | -121.317 | d35 | air |  |
| 36 | 218.322 | 9.674 | 1.80809 / 22.8 |  |
| 37 | -288.927 | 10 | air |  |
| 38 | infinity | 80 | 1.5168 / 64.2 | plane plate |
| 39 | infinity | 22.691 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.692 | 3.46913E-07 | -2.09957E-11 | -1.69093E-15 | -7.73283E-19 | 1.90207E-22 | -6.26777E-26 | 4.99264E-30 |
| 4 | -0.438 | 2.49771E-07 | -6.33341E-11 | 3.55868E-14 | -2.99827E-17 | 8.4866E-21 | -1.45275E-24 | 1.15164E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 37.25 | mm | 0.149 | printed | Table 9 |
| f_2 | focal length | position 2 | 44.72 | mm | 0.179 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
