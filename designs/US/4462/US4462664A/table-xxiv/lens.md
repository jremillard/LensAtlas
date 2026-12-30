# Zoom lens, 15 elements, 51.35 to 194.98 mm, f/2.91 to 4.15

- lens: US4462664A/table-xxiv
- source: US4462664A
- example: Table XXIV in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 51.35 to 194.98
- f_number: 2.91 to 4.15
- half_field_deg: 22.7 to 6.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 15 elements with spherical
surfaces only. The focal length is 51.35 to 194.98 mm at f/2.91 to 4.15, with a half field of 22.7
to 6.4 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 51.35 | 2.91 | 22.7 | 2.71 | 37.62 | 22.24 | 39.51169 |
| 2 | 85.07 | 3.4 | not given | 15.69 | 24.65 | 12.3 | 49.64942 |
| 3 | 135.12 | 3.75 | not given | 27.15 | 13.17 | 6 | 56.19263 |
| 4 | 194.98 | 4.15 | 6.4 | 32.12 | 3.25 | 1 | 66.72489 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.614 | 3 | 1.805 / 25.5 | element 1 |
| 2 | 43.179 | 11.8 | 1.487 / 70.4 | element 2 |
| 3 | -262.146 | 0.2 | air |  |
| 4 | 57.758 | 3.5 | 1.487 / 70.4 | element 3 |
| 5 | 84.442 | d5 | air |  |
| 6 | -1317.271 | 1.5 | 1.804 / 46.5 | element 4 |
| 7 | 36.278 | 5.516 | air |  |
| 8 | -44.483 | 1.5 | 1.773 / 49.6 | element 5 |
| 9 | 34.734 | 5 | 1.847 / 23.8 | element 6 |
| 10 | -219.127 | d10 | air |  |
| 11 | 234.035 | 3.35 | 1.699 / 30.1 | element 7 |
| 12 | -89.453 | 0.2 | air |  |
| 13 | 43.887 | 6.6 | 1.487 / 70.4 | element 8 |
| 14 | -58.165 | 1.5 | 1.785 / 26.1 | element 9 |
| 15 | 117.28 | d15 | air |  |
| 16 | 43.796 | 4.2 | 1.487 / 70.4 | element 10 |
| 17 | 1423.188 | 0.2 | air |  |
| 18 | 25.838 | 5.6 | 1.487 / 70.4 | element 11 |
| 19 | 64.901 | 4.495 | air |  |
| 20 | 27.729 | 2 | 1.805 / 25.5 | element 12 |
| 21 | 18.696 | 8.57 | air |  |
| 22 | 72.878 | 4.9 | 1.487 / 70.4 | element 13 |
| 23 | -31.396 | 2.125 | air |  |
| 24 | -23.175 | 1.2 | 1.804 / 46.5 | element 14 |
| 25 | 43.273 | 0.571 | air |  |
| 26 | 46.4 | 3.9 | 1.805 / 25.5 | element 15 |
| 27 | -124.368 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.35 | mm | 1.8 | printed | Table XXIV in text.md |
| f_2 | focal length | position 2 | 85.07 | mm | 2.98 | printed | Table XXIV in text.md |
| f_3 | focal length | position 3 | 135.12 | mm | 4.73 | printed | Table XXIV in text.md |
| f_4 | focal length | position 4 | 194.98 | mm | 6.82 | printed | Table XXIV in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the numbers give 51.9, 85.8, 136.5, 197.8 mm where the patent prints 51.35, 85.07,
  135.12, 194.98. All lenses of this patent come out about 1 % too long, and all group focal lengths
  of table XXVIII behind the stop too, so the printed values are for another colour or rounded, and
  not a sign of a misprint. The tolerance is wide for this reason.
- The spaces of table XXVI are printed in the reverse order of the focal lengths above them: with
  the first column at the longest focal length all four positions follow. They are put in the right
  order here.
- Stop: the iris is between elements 6 and 7 and moves with the group behind it. The text does not
  say where.
- The table was read by an AI from the text of the patent and traced before it was taken.
