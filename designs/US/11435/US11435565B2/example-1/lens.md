# Projection zoom lens, 12 elements, 18.21 to 29.09 mm, f/1.54 to 1.78

- lens: US11435565B2/example-1
- source: US11435565B2
- example: Example 1, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 18.21 to 29.09
- f_number: 1.54 to 1.78
- half_field_deg: 31.5 to 20.9
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection system and projection-type image
display apparatus". It has 12 elements with 4 aspheric surfaces. The focal length is 18.21 to 29.09
mm at f/1.54 to 1.78, with a half field of 31.5 to 20.9 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d8 | d10 | d13 | d15 | d20 | object distance |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.21 | 1.54 | 31.5 | 9.255 | 18.599 | 18.257 | 0.812 | 7.592 | 0.6 | 1800 |
| 2 | 29.09 | 1.78 | 20.9 | 4.778 | 0.8 | 16.63 | 9.309 | 8.131 | 15.467 | 1800 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -41.54 | 3.5 | 1.5311 / 55.91 | asphere |
| 2 | -42.42 | 0.3 | air | asphere |
| 3 | 93.65 | 1.6 | 1.48749 / 70.24 |  |
| 4 | 21.12 | 10.012 | air |  |
| 5 | -40.3 | 1.2 | 1.497 / 81.55 |  |
| 6 | 50.68 | d6 | air |  |
| 7 | 132.1 | 3.8 | 1.834 / 37.16 |  |
| 8 | -110.34 | d8 | air |  |
| 9 | 48.078 | 4.33 | 1.6935 / 53.21 |  |
| 10 | infinity | d10 | air |  |
| 11 | 40.64 | 8.8 | 1.48749 / 70.24 |  |
| 12 | -27.26 | 1.3 | 1.834 / 37.16 |  |
| 13 | -40.2 | d13 | air |  |
| 14 | 46.54 | 1.7 | 1.68948 / 31.02 | asphere |
| 15 | 19.13 | d15 | air | asphere |
| 16 | -19.7 | 1.1 | 1.8061 / 33.27 |  |
| 17 | 87.9 | 7.5 | 1.48749 / 70.24 |  |
| 18 | -23.4 | 0.17 | air |  |
| 19 | 198.27 | 7.5 | 1.6935 / 53.21 |  |
| 20 | -33.06 | d20 | air |  |
| 21 | 41.2 | 5 | 1.7432 / 49.34 |  |
| 22 | 159.7 | 5 | air |  |
| 23 | infinity | 26 | 1.5168 / 64.2 | plane plate |
| 24 | infinity | 9 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -8.418 | 3.1408E-05 | -6.78274E-08 | 1.16325E-10 | -9.77494E-14 | 2.32908E-17 | 4.63067E-20 |
| 2 | 1.815 | 4.47351E-05 | -7.59778E-08 | 1.04449E-10 | 2.30225E-14 | -1.879378E-16 | 2.314668E-19 |
| 14 | 0 | -1.11723E-04 | 7.94284E-07 | -4.14253E-09 | 1.05108E-11 | -4.04307E-15 | 0 |
| 15 | 0 | -1.22865E-04 | 8.72687E-07 | -4.3741E-09 | 2.55171E-12 | 7.5857E-14 | -2.30035E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.21 | mm | 0.0728 | printed | Table 2 |
| f_2 | focal length | position 2 | 29.09 | mm | 0.116 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The table was read by an AI from the text of the patent and traced before it was taken.
