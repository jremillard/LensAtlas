# Zoom lens, 15 elements, 41 to 195 mm, f/2.95 to 4.1

- lens: US4462664A/table-x
- source: US4462664A
- example: Table X in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 41 to 195
- f_number: 2.95 to 4.1
- half_field_deg: 27.8 to 6.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 15 elements with spherical
surfaces only. The focal length is 41 to 195 mm at f/2.95 to 4.1, with a half field of 27.8 to 6.3
degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d17 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 41 | 2.95 | 27.8 | 1 | 47.97 | 14.245 | 38.71634 |
| 2 | 85 | 3.5 | not given | 17.567 | 26.96 | 4.978 | 52.42976 |
| 3 | 135 | 3.7 | not given | 26.928 | 13.815 | 2.626 | 58.51606 |
| 4 | 195 | 4.1 | 6.3 | 31.136 | 2 | 0.5 | 68.16448 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.088 | 6.073 | 1.487 / 70.4 | element 1 |
| 2 | -357.22 | 0.2 | air |  |
| 3 | 81.894 | 6.904 | 1.517 / 69.7 | element 2 |
| 4 | -113.558 | 2 | 1.805 / 25.5 | element 3 |
| 5 | -741.212 | d5 | air |  |
| 6 | -145.203 | 2 | 1.85 / 32.2 | element 4 |
| 7 | 29.227 | 5.027 | air |  |
| 8 | -40.72 | 3.218 | 1.617 / 36.6 | element 5 |
| 9 | -28.743 | 0.329 | air |  |
| 10 | -34.696 | 2 | 1.62 / 60.3 | element 6 |
| 11 | 30.644 | 4.602 | 1.847 / 23.8 | element 7 |
| 12 | -836.811 | d12 | air |  |
| 13 | 244.236 | 3.347 | 1.847 / 23.8 | element 8 |
| 14 | -159.72 | 0.2 | air |  |
| 15 | 37.449 | 7.464 | 1.487 / 70.4 | element 9 |
| 16 | -59.792 | 1.5 | 1.847 / 23.8 | element 10 |
| 17 | 128.574 | d17 | air |  |
| 18 | 34.377 | 7.312 | 1.694 / 53.3 | element 11 |
| 19 | 125.375 | 12.722 | air |  |
| 20 | 40.777 | 1.5 | 1.834 / 37.3 | element 12 |
| 21 | 17.194 | 8.377 | 1.529 / 51.6 | element 13 |
| 22 | -45.367 | 4.5 | air |  |
| 23 | -23.943 | 1.5 | 1.85 / 32.2 | element 14 |
| 24 | 50.26 | 0.724 | air |  |
| 25 | 56.06 | 3.971 | 1.847 / 23.8 | element 15 |
| 26 | -75.126 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41 | mm | 1.44 | printed | Table X in text.md |
| f_2 | focal length | position 2 | 85 | mm | 2.98 | printed | Table X in text.md |
| f_3 | focal length | position 3 | 135 | mm | 4.73 | printed | Table X in text.md |
| f_4 | focal length | position 4 | 195 | mm | 6.83 | printed | Table X in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the numbers give 41.1, 85.2, 135.1, 195.0 mm where the patent prints 41, 85, 135,
  195. All lenses of this patent come out about 1 % too long, and all group focal lengths of table
  XXVIII behind the stop too, so the printed values are for another colour or rounded, and not a
  sign of a misprint. The tolerance is wide for this reason. The printed back focal length, 38.556
  mm, belongs to the first position; the numbers give 38.72.
- Stop: the iris is between elements 7 and 8 and moves with the group behind it. The text does not
  say where.
- The table was read by an AI from the text of the patent and traced before it was taken.
