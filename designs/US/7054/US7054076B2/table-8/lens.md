# Camera lens, 6 elements, 10 mm

- lens: US7054076B2/table-8
- source: US7054076B2
- example: Table 8, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: not given
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Pinotage, L.L.C. from the patent "Lens assembly and optical imaging system using
same". It has 6 elements with spherical surfaces only. The focal length is 10 mm, with a half field
of 20 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 20.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.109 | 1.178 | 1.744 / 44.72 | element 1 |
| 2 | infinity | 0.024 | air |  |
| 3 | 4.593 | 1.272 | 1.744 / 44.72 | element 2 |
| 4 | infinity | 0.718 | 1.75 / 34.95 | element 3 |
| 5 | 3.109 | 0.369 | air |  |
| 6 | infinity | 0.435 | air | stop |
| 7 | -4.404 | 0.695 | 1.717 / 29.51 | element 4 |
| 8 | 5.733 | 1.673 | 1.744 / 44.72 | element 5 |
| 9 | -5.733 | 0.126 | air |  |
| 10 | 19.846 | 1.178 | 1.744 / 44.72 | element 6 |
| 11 | -19.846 | 6.392354 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | lens table of Table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The field is the one the patent names for the invention as a whole, not next to the table.
