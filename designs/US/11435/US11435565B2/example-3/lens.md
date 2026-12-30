# Projection zoom lens, 13 elements, 17.79 to 26.69 mm, f/1.4 to 1.7

- lens: US11435565B2/example-3
- source: US11435565B2
- example: Example 3, in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 17.79 to 26.69
- f_number: 1.4 to 1.7
- half_field_deg: 32.1 to 22.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection system and projection-type image
display apparatus". It has 13 elements with 4 aspheric surfaces. The focal length is 17.79 to 26.69
mm at f/1.4 to 1.7, with a half field of 32.1 to 22.5 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d8 | d10 | d15 | d17 | d22 | object distance |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 17.79 | 1.4 | 32.1 | 14.976 | 9.137 | 28.921 | 0.8 | 7.207 | 0.6 | 2000 |
| 2 | 26.69 | 1.7 | 22.5 | 5.495 | 0.884 | 25.14 | 15.494 | 7.111 | 7.517 | 2000 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -30.527 | 3.8 | 1.5311 / 55.91 | asphere |
| 2 | -32.282 | 0.25 | air | asphere |
| 3 | 223.125 | 1.5 | 1.48749 / 70.24 |  |
| 4 | 23.114 | 10.382 | air |  |
| 5 | -42.15 | 1.2 | 1.497 / 81.55 |  |
| 6 | 54.4 | d6 | air |  |
| 7 | 176.295 | 4.3 | 1.8042 / 46.50 |  |
| 8 | -82.3 | d8 | air |  |
| 9 | 56.2 | 4.1 | 1.59522 / 67.74 |  |
| 10 | -828.8 | d10 | air |  |
| 11 | 68.46 | 8 | 1.58913 / 61.14 |  |
| 12 | -27.72 | 1.3 | 1.834 / 37.35 |  |
| 13 | -60.2 | 0.582 | air |  |
| 14 | -76.4 | 2.8 | 1.8042 / 46.50 |  |
| 15 | -49.2 | d15 | air |  |
| 16 | 35.835 | 1.7 | 1.80625 / 40.91 | asphere |
| 17 | 19.441 | d17 | air | asphere |
| 18 | -25.08 | 1.1 | 1.69895 / 30.13 |  |
| 19 | 41.8 | 6.9 | 1.48749 / 70.24 |  |
| 20 | -39.1 | 0.16 | air |  |
| 21 | 151 | 6.7 | 1.8042 / 46.50 |  |
| 22 | -37 | d22 | air |  |
| 23 | 61.6 | 4.35 | 1.6968 / 55.53 |  |
| 24 | -355 | 2 | air |  |
| 25 | infinity | 28 | 1.5168 / 64.2 | plane plate |
| 26 | infinity | 9.061 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -6.11 | 2.831896E-05 | -5.454844E-08 | 8.36631E-11 | -6.144841E-14 | -4.148633E-19 | 2.879177E-20 |
| 2 | 0.355 | 5.03994E-05 | -8.526254E-08 | 1.360817E-10 | -8.673815E-14 | -3.792207E-17 | 9.713868E-20 |
| 16 | 0 | -1.102896E-04 | 3.732354E-07 | 7.272159E-10 | -1.957892E-11 | 9.916072E-14 | -1.70652E-16 |
| 17 | 0 | -1.24304E-04 | 4.42568E-07 | 5.26979E-10 | -2.39735E-11 | 1.35546E-13 | -2.61793E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.79 | mm | 0.0712 | printed | Table 14 |
| f_2 | focal length | position 2 | 26.69 | mm | 0.107 | printed | Table 14 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The table was read by an AI from the text of the patent and traced before it was taken.
