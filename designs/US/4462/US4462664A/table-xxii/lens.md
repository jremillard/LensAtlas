# Zoom lens, 13 elements, 51.5 to 145 mm, f/3.2 to 4.12

- lens: US4462664A/table-xxii
- source: US4462664A
- example: Table XXII in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 51.5 to 145
- f_number: 3.2 to 4.12
- half_field_deg: 22.8 to 8.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 13 elements with spherical
surfaces only. The focal length is 51.5 to 145 mm at f/3.2 to 4.12, with a half field of 22.8 to 8.5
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

| position | focal length | F-number | half field (deg) | d5 | d10 | d23 |
|---|---|---|---|---|---|---|
| 1 | 51.5 | 3.2 | 22.8 | 2 | 37.8 | 38.2092 |
| 2 | 65 | 3.48 | not given | 5.63 | 29.28 | 42.90594 |
| 3 | 80 | 3.61 | not given | 9.14 | 21.5 | 47.28418 |
| 4 | 145 | 4.12 | 8.5 | 16.17 | 2 | 59.3415 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 154.274 | 2 | 1.805 / 25.5 | element 1 |
| 2 | 60.625 | 7.482 | 1.603 / 60.7 | element 2 |
| 3 | -166.752 | 0.2 | air |  |
| 4 | 49.425 | 4.711 | 1.487 / 70.4 | element 3 |
| 5 | 976.009 | d5 | air |  |
| 6 | -111.965 | 1.5 | 1.834 / 37.3 | element 4 |
| 7 | 29.937 | 4.683 | air |  |
| 8 | -40.282 | 1.5 | 1.487 / 70.4 | element 5 |
| 9 | 34.267 | 4.19 | 1.847 / 23.8 | element 6 |
| 10 | -661.409 | d10 | air |  |
| 11 | 58.78 | 3.37 | 1.785 / 25.7 | element 7 |
| 12 | 588.325 | 0.2 | air |  |
| 13 | 40.593 | 6.062 | 1.518 / 59 | element 8 |
| 14 | -38.79 | 1.5 | 1.805 / 25.5 | element 9 |
| 15 | 60.207 | 0.2 | air |  |
| 16 | 29.884 | 4.661 | 1.603 / 60.7 | element 10 |
| 17 | infinity | 15.024 | air |  |
| 18 | 47.488 | 1.5 | 1.834 / 37.3 | element 11 |
| 19 | 17.934 | 0.309 | air |  |
| 20 | 18.509 | 5.462 | 1.632 / 34.8 | element 12 |
| 21 | -62.404 | 6.267 | air |  |
| 22 | -19.946 | 1.5 | 1.834 / 37.3 | element 13 |
| 23 | -58.48 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.5 | mm | 1.8 | printed | Table XXII in text.md |
| f_2 | focal length | position 2 | 65 | mm | 2.28 | printed | Table XXII in text.md |
| f_3 | focal length | position 3 | 80 | mm | 2.8 | printed | Table XXII in text.md |
| f_4 | focal length | position 4 | 145 | mm | 5.08 | printed | Table XXII in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the numbers give 50.9, 65.1, 82.4, 144.9 mm where the patent prints 51.5, 65, 80,
  145. The third one is 3 % off; one of its spaces may be printed slightly wrong. The tolerance is
  wide for this reason. The printed back focal length, 38.59 mm, belongs to the first position; the
  numbers give 38.21.
- Misprint: the table prints +166.752 for radius 3. The claim that repeats the table prints
  -166.752, and only that gives the printed focal lengths. The rows XX and XXII of table XXVIII are
  interchanged.
- Stop: the iris is between elements 6 and 7 and moves with the group behind it. The text does not
  say where.
- The table was read by an AI from the text of the patent and traced before it was taken.
