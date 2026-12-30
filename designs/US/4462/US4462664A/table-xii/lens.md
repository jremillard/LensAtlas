# Zoom lens, 14 elements, 51.5 to 195 mm, f/2.95 to 4.1

- lens: US4462664A/table-xii
- source: US4462664A
- example: Table XII in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 51.5 to 195
- f_number: 2.95 to 4.1
- half_field_deg: 22.8 to 6.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 51.5 to 195 mm at f/2.95 to 4.1, with a half field of 22.8 to 6.3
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

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 51.5 | 2.95 | 22.8 | 2.174 | 39.191 | 12.937 | 38.96122 |
| 2 | 85 | 3.5 | not given | 12.738 | 25.95 | 8.055 | 46.70071 |
| 3 | 135 | 3.7 | not given | 18.123 | 12.813 | 3.253 | 59.65974 |
| 4 | 195 | 4.1 | 6.3 | 22.25 | 2 | 0.5 | 69.75457 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.685 | 2 | 1.785 / 28.7 | element 1 |
| 2 | 35.419 | 11.322 | 1.487 / 70.4 | element 2 |
| 3 | -300.792 | 0.2 | air |  |
| 4 | 70.392 | 4.236 | 1.487 / 70.4 | element 3 |
| 5 | 260.451 | d5 | air |  |
| 6 | -218.893 | 1.5 | 1.773 / 49.6 | element 4 |
| 7 | 33.369 | 5.032 | air |  |
| 8 | -50.332 | 1.5 | 1.697 / 55.5 | element 5 |
| 9 | 29.315 | 5.544 | 1.847 / 23.8 | element 6 |
| 10 | 372.944 | d10 | air |  |
| 11 | 278.949 | 3.349 | 1.785 / 25.7 | element 7 |
| 12 | -112.134 | 0.2 | air |  |
| 13 | 37.648 | 8.126 | 1.487 / 70.4 | element 8 |
| 14 | -46.741 | 1.5 | 1.785 / 28.7 | element 9 |
| 15 | 130.107 | d15 | air |  |
| 16 | 30.554 | 5.344 | 1.589 / 61.3 | element 10 |
| 17 | 161.993 | 9.765 | air |  |
| 18 | 53.104 | 1.5 | 1.805 / 25.5 | element 11 |
| 19 | 26.732 | 0.998 | air |  |
| 20 | 35.956 | 4.621 | 1.603 / 60.7 | element 12 |
| 21 | -86.528 | 10 | air |  |
| 22 | -20.688 | 1.2 | 1.773 / 49.6 | element 13 |
| 23 | 36.746 | 6.262 | 1.673 / 32.2 | element 14 |
| 24 | -36.746 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.5 | mm | 1.8 | printed | Table XII in text.md |
| f_2 | focal length | position 2 | 85 | mm | 2.98 | printed | Table XII in text.md |
| f_3 | focal length | position 3 | 135 | mm | 4.73 | printed | Table XII in text.md |
| f_4 | focal length | position 4 | 195 | mm | 6.83 | printed | Table XII in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the numbers give 51.7, 85.5, 136.3, 197.9 mm where the patent prints 51.5, 85, 135,
  195. All lenses of this patent come out about 1 % too long, and all group focal lengths of table
  XXVIII behind the stop too, so the printed values are for another colour or rounded, and not a
  sign of a misprint. The tolerance is wide for this reason. The printed back focal length, 38.55
  mm, belongs to the first position; the numbers give 38.96.
- Misprint: the table, and the claim that repeats it, print the index 1.728 (Abbe number 28.7) for
  surfaces 1 and 14. With 1.785 the first group and the first part of the third group have the focal
  lengths 1.47 and 1.63 of table XXVIII (as printed 1.42 and 1.45), and the four focal lengths
  follow like in the other lenses; as printed they are 45, 72, 108 and 143 mm. The Abbe numbers are
  left as printed; a glass with the index 1.785 has about 26.
- Stop: the iris is between elements 6 and 7 and moves with the group behind it. The text does not
  say where.
- The table was read by an AI from the text of the patent and traced before it was taken.
