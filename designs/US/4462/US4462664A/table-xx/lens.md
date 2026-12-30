# Zoom lens, 14 elements, 38 mm, f/2.95

- lens: US4462664A/table-xx
- source: US4462664A
- example: Table XX, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 38
- f_number: 2.95
- half_field_deg: 29.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 38 mm at f/2.95, with a half field of 29.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.075 | 2 | 1.824 / 32.4 | element 1 |
| 2 | 35.07 | 10.644 | 1.487 / 70.4 | element 2 |
| 3 | infinity | 0.2 | air |  |
| 4 | 42.216 | 7.293 | 1.64 / 60.2 | element 3 |
| 5 | -551.202 | 1.417 | air |  |
| 6 | 3577.318 | 1.5 | 1.773 / 49.6 | element 4 |
| 7 | 22.455 | 4.403 | air |  |
| 8 | -36.651 | 1.5 | 1.697 / 55.5 | element 5 |
| 9 | 23.13 | 4.494 | 1.847 / 23.8 | element 6 |
| 10 | 305.162 | 27.789 | air |  |
| 11 | 182.035 | 3.349 | 1.805 / 25.5 | element 7 |
| 12 | -83.526 | 0.2 | air |  |
| 13 | 31.013 | 6.56 | 1.487 / 70.4 | element 8 |
| 14 | -39.407 | 1.5 | 1.789 / 27.5 | element 9 |
| 15 | 83.438 | 19.239 | air |  |
| 16 | 24.898 | 5.344 | 1.592 / 60.5 | element 10 |
| 17 | 131.219 | 4.888 | air |  |
| 18 | 51.764 | 1.5 | 1.805 / 25.5 | element 11 |
| 19 | 22.511 | 1.477 | air |  |
| 20 | 32.129 | 6.196 | 1.599 / 62.1 | element 12 |
| 21 | -44.403 | 6 | air |  |
| 22 | -18.935 | 1.2 | 1.764 / 47.9 | element 13 |
| 23 | 31.004 | 7.807 | 1.692 / 36.9 | element 14 |
| 24 | -31.715 | 38.596006 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 38 | mm | 0.152 | printed | lens table of Table XX in text.md |
| bf | paraxial focus from the last surface of the table |  | 38.572 | mm | 0.154 | printed | lens table of Table XX in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the iris is between elements 6 and 7 and moves with the group behind it. The text does not
  say where.
- This is the setting for the shortest focal length. Table XXI prints spaces for 38, 70, 110 and 146
  mm at f/2.95 to f/4.1, but they do not fit this table: its first value behind surface 10 is 28.58
  instead of 27.789, and with its values the focal lengths come out 37.3, 68.2, 106.1 and 138.8 mm.
  If the space behind surface 10 were 0.791 smaller at every position, they would come out 38.1,
  70.2, 109.9 and 144.6 mm. So the other positions are left out.
