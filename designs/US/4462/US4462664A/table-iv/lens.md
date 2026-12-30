# Zoom lens, 14 elements, 51.5 to 195 mm, f/2.9 to 4.1

- lens: US4462664A/table-iv
- source: US4462664A
- example: Table IV in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 51.5 to 195
- f_number: 2.9 to 4.1
- half_field_deg: 22.8 to 6.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 51.5 to 195 mm at f/2.9 to 4.1, with a half field of 22.8 to 6.3
degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 51.5 | 2.9 | 22.8 | 1 | 46.831 | 9.109 | 39.09085 |
| 2 | 85 | 3.35 | not given | 13.307 | 30.407 | 4.571 | 47.99815 |
| 3 | 135 | 3.73 | not given | 22.522 | 14.997 | 2.208 | 56.88722 |
| 4 | 195 | 4.1 | 6.3 | 27.537 | 2 | 0.5 | 67.03232 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.606 | 6.157 | 1.517 / 69.7 | element 1 |
| 2 | -204.977 | 0.2 | air |  |
| 3 | 99.209 | 6.256 | 1.487 / 70.4 | element 2 |
| 4 | -121.897 | 2 | 1.847 / 23.8 | element 3 |
| 5 | -1311.231 | d5 | air |  |
| 6 | -207.668 | 1.5 | 1.713 / 53.9 | element 4 |
| 7 | 39.369 | 4.571 | air |  |
| 8 | -48.686 | 2 | 1.697 / 55.5 | element 5 |
| 9 | 39.043 | 4.988 | 1.847 / 23.8 | element 6 |
| 10 | -564.889 | d10 | air |  |
| 11 | 54.481 | 5.338 | 1.607 / 56.7 | element 7 |
| 12 | -374.746 | 0.2 | air |  |
| 13 | 77.405 | 7.895 | 1.581 / 40.9 | element 8 |
| 14 | -36.501 | 1.5 | 1.847 / 23.8 | element 9 |
| 15 | 194.707 | d15 | air |  |
| 16 | 26.911 | 8.076 | 1.525 / 60 | element 10 |
| 17 | -1041.865 | 9.346 | air |  |
| 18 | 52.178 | 1.838 | 1.559 / 64.4 | element 11 |
| 19 | 21.897 | 3.425 | air |  |
| 20 | 28.087 | 5.298 | 1.627 / 34.6 | element 12 |
| 21 | -62.138 | 2.562 | air |  |
| 22 | -23.6 | 1.5 | 1.834 / 37.3 | element 13 |
| 23 | 28.021 | 0.445 | air |  |
| 24 | 28.914 | 4.385 | 1.619 / 35.4 | element 14 |
| 25 | -118.264 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.5 | mm | 1.8 | printed | Table IV in text.md |
| f_2 | focal length | position 2 | 85 | mm | 2.98 | printed | Table IV in text.md |
| f_3 | focal length | position 3 | 135 | mm | 4.73 | printed | Table IV in text.md |
| f_4 | focal length | position 4 | 195 | mm | 6.83 | printed | Table IV in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the numbers give 52.0, 85.9, 136.8, 198.5 mm where the patent prints 51.5, 85, 135,
  195. All lenses of this patent come out about 1 % too long, and all group focal lengths of table
  XXVIII behind the stop too, so the printed values are for another colour or rounded, and not a
  sign of a misprint. The tolerance is wide for this reason. The printed back focal length, 38.539
  mm, belongs to the first position; the numbers give 39.09.
- Stop: the iris is between elements 6 and 7 and moves with the group behind it. The text does not
  say where.
- The table was read by an AI from the text of the patent and traced before it was taken.
