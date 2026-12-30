# Zoom lens, 13 elements, 51.5 to 195 mm, f/2.88 to 4.12

- lens: US4462664A/table-i
- source: US4462664A
- example: Table I in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 51.5 to 195
- f_number: 2.88 to 4.12
- half_field_deg: 22.8 to 6.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 13 elements with spherical
surfaces only. The focal length is 51.5 to 195 mm at f/2.88 to 4.12, with a half field of 22.8 to
6.3 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 51.5 | 2.88 | 22.8 | 1 | 49.31 | 10.825 | 40.61596 |
| 2 | 85 | 3.35 | not given | 15.525 | 31.944 | 5.46 | 49.05026 |
| 3 | 135 | 3.73 | not given | 25.714 | 15.651 | 2.224 | 58.63255 |
| 4 | 195 | 4.12 | 6.3 | 31.992 | 2 | 0.5 | 68.06373 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -331.909 | 2 | 1.847 / 23.8 | element 1 |
| 2 | 77.893 | 8.325 | 1.531 / 50.9 | element 2 |
| 3 | -105.577 | 0.2 | air |  |
| 4 | 75.55 | 5.264 | 1.741 / 35.1 | element 3 |
| 5 | -738.126 | d5 | air |  |
| 6 | -273.757 | 4.99 | 1.847 / 23.8 | element 4 |
| 7 | -39.174 | 2 | 1.697 / 55.5 | element 5 |
| 8 | 74.538 | 4.086 | air |  |
| 9 | -53.121 | 1.5 | 1.697 / 55.5 | element 6 |
| 10 | 148.879 | d10 | air |  |
| 11 | 46.961 | 4.902 | 1.608 / 40 | element 7 |
| 12 | -929.669 | 0.2 | air |  |
| 13 | 726.86 | 6.485 | 1.587 / 51.7 | element 8 |
| 14 | -31.445 | 1.5 | 1.847 / 23.8 | element 9 |
| 15 | -260.591 | d15 | air |  |
| 16 | 23.96 | 8.148 | 1.517 / 69.7 | element 10 |
| 17 | 249.885 | 11.397 | air |  |
| 18 | 64.858 | 1.5 | 1.804 / 46.5 | element 11 |
| 19 | 16.77 | 0.467 | air |  |
| 20 | 18.004 | 6.44 | 1.648 / 33.8 | element 12 |
| 21 | -46.653 | 2.692 | air |  |
| 22 | -18.862 | 1.5 | 1.834 / 37.3 | element 13 |
| 23 | -106.74 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.5 | mm | 1.8 | printed | Table I in text.md |
| f_2 | focal length | position 2 | 85 | mm | 2.98 | printed | Table I in text.md |
| f_3 | focal length | position 3 | 135 | mm | 4.73 | printed | Table I in text.md |
| f_4 | focal length | position 4 | 195 | mm | 6.83 | printed | Table I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the numbers give 52.0, 85.5, 136.1, 197.2 mm where the patent prints 51.5, 85, 135,
  195. All lenses of this patent come out about 1 % too long, and all group focal lengths of table
  XXVIII behind the stop too, so the printed values are for another colour or rounded, and not a
  sign of a misprint. The tolerance is wide for this reason. The printed back focal length, 40.106
  mm, belongs to the first position; the numbers give 40.62.
- Stop: the iris is between elements 6 and 7 and moves with the group behind it. The text does not
  say where.
- The table was read by an AI from the text of the patent and traced before it was taken.
