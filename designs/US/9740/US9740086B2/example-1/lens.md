# Projection zoom lens, 18 elements, 37.24 to 44.68 mm, f/2.39 to 2.61

- lens: US9740086B2/example-1
- source: US9740086B2
- example: Example 1, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 37.24 to 44.68
- f_number: 2.39 to 2.61
- half_field_deg: 40 to 35
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Wide field angle projection system and
projection-type image display apparatus". It has 18 elements with 2 aspheric surfaces. The focal
length is 37.24 to 44.68 mm at f/2.39 to 2.61, with a half field of 40 to 35 degrees. The table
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

| position | focal length | F-number | half field (deg) | d4 | d14 | d17 | d21 | d29 | d35 | object distance |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 37.24 | 2.39 | 40 | 12.92 | 107.89 | 23.34 | 13.67 | 0.8 | 20.7 | 3900 |
| 2 | 44.68 | 2.61 | 35 | 12.92 | 71.33 | 35.37 | 16.07 | 3.13 | 40.5 | 3900 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 335.376 | 9.076 | 1.51633 / 64.1 |  |
| 2 | 702.836 | 0.3 | air |  |
| 3 | 105.439 | 5 | 1.53116 / 56.0 | asphere |
| 4 | 71.594 | d4 | air | asphere |
| 5 | 96.772 | 4 | 1.84666 / 23.8 |  |
| 6 | 50.131 | 26.53 | air |  |
| 7 | -1007.624 | 3.5 | 1.618 / 63.4 |  |
| 8 | 86.2 | 19.498 | air |  |
| 9 | -92.024 | 3.2 | 1.437 / 95.1 |  |
| 10 | 242.95 | 9.337 | air |  |
| 11 | -335.752 | 4.46 | 1.84666 / 23.8 |  |
| 12 | -205.384 | 1 | air |  |
| 13 | 156.742 | 19.443 | 1.60342 / 38.0 |  |
| 14 | -153.835 | d14 | air |  |
| 15 | infinity | 35.276 | air | stop |
| 16 | 120.32 | 8.207 | 1.69895 / 30.1 |  |
| 17 | 373.545 | d17 | air |  |
| 18 | 105.477 | 6.767 | 1.48749 / 70.5 |  |
| 19 | -1968.326 | 9.253 | air |  |
| 20 | 93.78 | 2 | 1.497 / 81.5 |  |
| 21 | 57.203 | d21 | air |  |
| 22 | -60.94 | 2.6 | 1.90366 / 31.3 |  |
| 23 | 490.086 | 0.579 | air |  |
| 24 | 190.114 | 12.575 | 1.8061 / 33.3 |  |
| 25 | -79.729 | 0.3 | air |  |
| 26 | 1107.211 | 12.851 | 1.497 / 81.5 |  |
| 27 | -56.674 | 2.473 | air |  |
| 28 | -51.456 | 2 | 1.8061 / 33.3 |  |
| 29 | -87.986 | d29 | air |  |
| 30 | 176.144 | 14.894 | 1.437 / 95.1 |  |
| 31 | -68.984 | 0.2 | air |  |
| 32 | -80.185 | 2.8 | 1.8061 / 33.3 |  |
| 33 | 94.507 | 1.866 | air |  |
| 34 | 104.788 | 13.954 | 1.437 / 95.1 |  |
| 35 | -123.359 | d35 | air |  |
| 36 | 265.676 | 9.283 | 1.80809 / 22.8 |  |
| 37 | -244.816 | 10 | air |  |
| 38 | infinity | 85 | 1.5168 / 64.2 | plane plate |
| 39 | infinity | 22.48 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1.002 | 3.16208E-07 | -2.27133E-11 | -3.23103E-15 | -2.20822E-19 | 7.7216E-23 | -3.53694E-26 | 2.46508E-30 |
| 4 | -0.335 | 1.19091E-07 | -7.8622E-11 | 3.06546E-14 | -2.93411E-17 | 8.70986E-21 | -1.37616E-24 | 9.35687E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 37.24 | mm | 0.149 | printed | Table 1 |
| f_2 | focal length | position 2 | 44.68 | mm | 0.179 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
