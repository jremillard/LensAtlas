# Zoom lens, 9 elements, 23.84 to 87.41 mm, f/5.7 to 9.6

- lens: US6043939A/table-5
- source: US6043939A
- example: Table 5 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 23.84 to 87.41
- f_number: 5.7 to 9.6
- half_field_deg: 35.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Three-group zoom lens". It has 9
elements and 4 aspheric surfaces. The focal length is 23.84 to 87.41 mm at f/5.7 to 9.6, with a half
field of 35.7 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 23.84 | 5.7 | 35.7 | 3.03 | 10.16 | 3.801143 |
| 2 | 87.41 | 9.6 | not given | 11.81 | 1.6 | 51.45682 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.123 | 3.23 | 1.6685 / 32.2 | element 1 |
| 2 | -72.11 | 0.62 | air |  |
| 3 | -31.582 | 1 | 1.834 / 27.3 | element 2 |
| 4 | 70.055 | 0.1 | air |  |
| 5 | 8.418 | 1.15 | 1.49 / 56.9 | element 3 |
| 6 | 11.36 | d6 | air |  |
| 7 | infinity | 1.58 | air | stop |
| 8 | -5.925 | 1 | 1.5205 / 64.2 | element 4 |
| 9 | -7.552 | 0.1 | air |  |
| 10 | 14.617 | 2.48 | 1.48749 / 70.4 | element 5 |
| 11 | -12.575 | 0.1 | air |  |
| 12 | -64.747 | 1 | 1.834 / 29.8 | element 6 |
| 13 | 34.265 | 0.33 | air |  |
| 14 | 143.365 | 1.42 | 1.80822 / 24.6 | element 7, asphere |
| 15 | -29.193 | d15 | air | asphere |
| 16 | -10.585 | 1 | 1.49023 / 57.5 | element 8, asphere |
| 17 | -16.199 | 0.1 | air | asphere |
| 18 | -13.745 | 1 | 1.61187 / 60.7 | element 9 |
| 19 | 183.207 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0.0052557 | -8.123454E-05 | -3.028719E-07 | -5.076391E-09 | -3.201171E-11 |
| 15 | -0.2785561 | 5.084662E-05 | 4.788426E-07 | 8.285935E-09 | 5.741405E-11 |
| 16 | -1.5103492 | 3.297583E-05 | 2.533834E-08 | -4.571333E-09 | -1.111572E-10 |
| 17 | 0.2373835 | -2.626993E-05 | -1.704253E-07 | -2.004114E-09 | -3.486062E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.84 | mm | 0.0954 | printed | Table 5 in text.md |
| f_2 | focal length | position 2 | 87.41 | mm | 0.35 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the index of the lens between surfaces 14 and 15 is printed as 1.30822 and
  taken as 1.80822. Both focal lengths then follow to four digits.
- The table was read by an AI from the text of the patent and traced before it was taken.
