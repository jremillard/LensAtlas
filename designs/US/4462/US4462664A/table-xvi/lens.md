# Zoom lens, 14 elements, 51.5 to 195 mm, f/2.8 to 4.12

- lens: US4462664A/table-xvi
- source: US4462664A
- example: Table XVI in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 51.5 to 195
- f_number: 2.8 to 4.12
- half_field_deg: 22.8 to 6.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 51.5 to 195 mm at f/2.8 to 4.12, with a half field of 22.8 to 6.3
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
| 1 | 51.5 | 2.8 | 22.8 | 1 | 46.933 | 10.275 | 38.9433 |
| 2 | 85 | 3.35 | not given | 13.397 | 30.323 | 5.303 | 48.20294 |
| 3 | 135 | 3.73 | not given | 23.707 | 14.94 | 2.4 | 56.57042 |
| 4 | 195 | 4.12 | 6.3 | 29.111 | 2 | 0.5 | 66.37871 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.324 | 6.157 | 1.517 / 69.7 | element 1 |
| 2 | -225.278 | 0.2 | air |  |
| 3 | 107.461 | 6.256 | 1.487 / 70.4 | element 2 |
| 4 | -125.129 | 2 | 1.847 / 23.8 | element 3 |
| 5 | -998.95 | d5 | air |  |
| 6 | -175.603 | 1.5 | 1.713 / 53.9 | element 4 |
| 7 | 42.006 | 4.571 | air |  |
| 8 | -55.596 | 2 | 1.697 / 55.5 | element 5 |
| 9 | 38.48 | 4.988 | 1.847 / 23.8 | element 6 |
| 10 | -2603.4 | d10 | air |  |
| 11 | 57.23 | 5.338 | 1.607 / 56.7 | element 7 |
| 12 | -355.668 | 0.2 | air |  |
| 13 | 97.881 | 7.895 | 1.581 / 40.9 | element 8 |
| 14 | -38.031 | 1.5 | 1.847 / 23.8 | element 9 |
| 15 | 383.703 | d15 | air |  |
| 16 | 26.072 | 8.076 | 1.517 / 69.7 | element 10 |
| 17 | 264.855 | 11.774 | air |  |
| 18 | 57.188 | 2.581 | 1.487 / 70.4 | element 11 |
| 19 | 157.667 | 0.588 | air |  |
| 20 | 132.141 | 1.5 | 1.786 / 43.9 | element 12 |
| 21 | 17.553 | 0.559 | air |  |
| 22 | 18.852 | 6.418 | 1.648 / 33.8 | element 13 |
| 23 | -54.308 | 2.694 | air |  |
| 24 | -20.096 | 1.5 | 1.8 / 42.3 | element 14 |
| 25 | -96.886 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.5 | mm | 1.8 | printed | Table XVI in text.md |
| f_2 | focal length | position 2 | 85 | mm | 2.98 | printed | Table XVI in text.md |
| f_3 | focal length | position 3 | 135 | mm | 4.73 | printed | Table XVI in text.md |
| f_4 | focal length | position 4 | 195 | mm | 6.83 | printed | Table XVI in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the numbers give 51.8, 85.3, 136.4, 197.7 mm where the patent prints 51.5, 85, 135,
  195. All lenses of this patent come out about 1 % too long, and all group focal lengths of table
  XXVIII behind the stop too, so the printed values are for another colour or rounded, and not a
  sign of a misprint. The tolerance is wide for this reason. The printed back focal length, 38.54
  mm, belongs to the first position; the numbers give 38.94.
- Stop: the iris is between elements 6 and 7 and moves with the group behind it. The text does not
  say where.
- The table was read by an AI from the text of the patent and traced before it was taken.
