# Zoom lens, 15 elements, 51.44 to 194.05 mm, f/2.91 to 4.15

- lens: US4462664A/table-xxv
- source: US4462664A
- example: Table XXV in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 51.44 to 194.05
- f_number: 2.91 to 4.15
- half_field_deg: 22.8 to 6.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 15 elements with spherical
surfaces only. The focal length is 51.44 to 194.05 mm at f/2.91 to 4.15, with a half field of 22.8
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
| 1 | 51.44 | 2.91 | 22.8 | 2.64 | 40.44 | 22.38 | 39.85465 |
| 2 | 84.39 | 3.4 | not given | 15.16 | 26.33 | 13.68 | 50.50172 |
| 3 | 133.96 | 3.75 | not given | 25.55 | 13.95 | 7.12 | 59.44183 |
| 4 | 194.05 | 4.15 | 6.4 | 30.45 | 3.75 | 1.01 | 71.69463 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.881 | 3 | 1.805 / 25.5 | element 1 |
| 2 | 48.966 | 12.25 | 1.487 / 70.4 | element 2 |
| 3 | -164.561 | 0.21 | air |  |
| 4 | 45.744 | 3.5 | 1.517 / 64.2 | element 3 |
| 5 | 64.414 | d5 | air |  |
| 6 | 230.226 | 1.5 | 1.713 / 53.9 | element 4 |
| 7 | 32.025 | 5.2 | air |  |
| 8 | -39.59 | 1.5 | 1.773 / 49.6 | element 5 |
| 9 | 36.704 | 5 | 1.847 / 23.8 | element 6 |
| 10 | -235.177 | d10 | air |  |
| 11 | -166.537 | 2.8 | 1.785 / 26.1 | element 7 |
| 12 | -72.127 | 0.2 | air |  |
| 13 | 46.928 | 7.3 | 1.487 / 70.4 | element 8 |
| 14 | -50.494 | 1.5 | 1.785 / 26.1 | element 9 |
| 15 | 526.365 | d15 | air |  |
| 16 | 64.334 | 4.2 | 1.487 / 70.4 | element 10 |
| 17 | -211.416 | 0.2 | air |  |
| 18 | 29.665 | 5.45 | 1.487 / 70.4 | element 11 |
| 19 | 76.428 | 9.37 | air |  |
| 20 | 26.516 | 2 | 1.847 / 23.8 | element 12 |
| 21 | 19.733 | 6.68 | air |  |
| 22 | 64.036 | 5.2 | 1.487 / 70.4 | element 13 |
| 23 | -30.409 | 1.28 | air |  |
| 24 | -25.289 | 1.2 | 1.804 / 46.5 | element 14 |
| 25 | 52.13 | 3.23 | air |  |
| 26 | 67.262 | 4.28 | 1.805 / 25.5 | element 15 |
| 27 | -189.602 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.44 | mm | 1.8 | printed | Table XXV in text.md |
| f_2 | focal length | position 2 | 84.39 | mm | 2.95 | printed | Table XXV in text.md |
| f_3 | focal length | position 3 | 133.96 | mm | 4.69 | printed | Table XXV in text.md |
| f_4 | focal length | position 4 | 194.05 | mm | 6.79 | printed | Table XXV in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the numbers give 52.1, 85.8, 136.7, 199.2 mm where the patent prints 51.44, 84.39,
  133.96, 194.05. All lenses of this patent come out about 1 % too long, and all group focal lengths
  of table XXVIII behind the stop too, so the printed values are for another colour or rounded, and
  not a sign of a misprint. The tolerance is wide for this reason.
- The spaces of table XXVII are printed in the reverse order of the focal lengths above them. They
  are put in the right order here.
- Misprint, probably: the table, and the claim that repeats it, print 62.262 for radius 26. With
  67.262 the last part of the lens has the focal length -0.69 and the whole rear part 1.58 (times
  51.44 mm) that table XXVIII prints; as printed they are -0.72 and 1.54 and the focal lengths come
  out 2.5 to 4 % too short.
- Stop: the iris is between elements 6 and 7 and moves with the group behind it. The text does not
  say where.
- The table was read by an AI from the text of the patent and traced before it was taken.
