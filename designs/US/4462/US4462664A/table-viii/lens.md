# Zoom lens, 12 elements, 51.5 to 195 mm, f/2.8 to 4

- lens: US4462664A/table-viii
- source: US4462664A
- example: Table VIII in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 51.5 to 195
- f_number: 2.8 to 4
- half_field_deg: 22.8 to 6.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 12 elements with spherical
surfaces only. The focal length is 51.5 to 195 mm at f/2.8 to 4, with a half field of 22.8 to 6.3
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

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 51.5 | 2.8 | 22.8 | 2.822 | 47.717 | 4.906 | 38.70899 |
| 2 | 85 | 3.3 | not given | 12.015 | 30.486 | 1.699 | 50.04506 |
| 3 | 135 | 3.6 | not given | 25.282 | 15.603 | 0.788 | 52.6802 |
| 4 | 195 | 4 | 6.3 | 29.739 | 2 | 0.5 | 62.34825 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 311.481 | 2 | 1.847 / 23.8 | element 1 |
| 2 | 68.476 | 9.718 | 1.589 / 62.6 | element 2 |
| 3 | -108.672 | 0.2 | air |  |
| 4 | 50.06 | 4.222 | 1.69 / 31 | element 3 |
| 5 | 84.784 | d5 | air |  |
| 6 | 508.164 | 5.563 | 1.847 / 23.8 | element 4 |
| 7 | -47.257 | 2 | 1.696 / 55.1 | element 5 |
| 8 | 41.931 | 5.239 | air |  |
| 9 | -38.143 | 1.5 | 1.711 / 53.9 | element 6 |
| 10 | infinity | d10 | air |  |
| 11 | 59.518 | 7.648 | 1.571 / 51.1 | element 7 |
| 12 | -30.945 | 1.5 | 1.831 / 24.2 | element 8 |
| 13 | -106.827 | d13 | air |  |
| 14 | 22.295 | 7.351 | 1.487 / 70.4 | element 9 |
| 15 | 85.618 | 18.021 | air |  |
| 16 | 54.725 | 5.731 | 1.631 / 34.2 | element 10 |
| 17 | -16.627 | 1.5 | 1.806 / 40.7 | element 11 |
| 18 | -68.855 | 2.363 | air |  |
| 19 | -19.62 | 1.5 | 1.806 / 40.7 | element 12 |
| 20 | -53.856 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.5 | mm | 1.8 | printed | Table VIII in text.md |
| f_2 | focal length | position 2 | 85 | mm | 2.98 | printed | Table VIII in text.md |
| f_3 | focal length | position 3 | 135 | mm | 4.73 | printed | Table VIII in text.md |
| f_4 | focal length | position 4 | 195 | mm | 6.83 | printed | Table VIII in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the numbers give 51.7, 85.4, 135.7, 196.5 mm where the patent prints 51.5, 85, 135,
  195. All lenses of this patent come out about 1 % too long, and all group focal lengths of table
  XXVIII behind the stop too, so the printed values are for another colour or rounded, and not a
  sign of a misprint. The tolerance is wide for this reason. The printed back focal length, 38.547
  mm, belongs to the first position; the numbers give 38.71.
- Stop: the iris is between elements 6 and 7 and moves with the group behind it. The text does not
  say where.
- The table was read by an AI from the text of the patent and traced before it was taken.
