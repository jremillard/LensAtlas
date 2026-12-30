# Camera lens, 6 elements, 10 mm

- lens: US7054076B2/table-5
- source: US7054076B2
- example: Table 5, in text.md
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
| 1 | 9.222 | 1.076007 | 1.757 / 47.81 | element 1 |
| 2 | 56.061 | 0.054011 | air |  |
| 3 | 4.419 | 1.422968 | 1.717 / 47.96 | element 2 |
| 4 | infinity | 0.717463 | 1.673 / 32.25 | element 3 |
| 5 | 2.839 | 0.368895 | air |  |
| 6 | infinity | 0.434663 | air | stop |
| 7 | -5.014 | 0.693547 | 1.673 / 32.25 | element 4 |
| 8 | 7.383 | 1.195772 | 1.717 / 47.96 | element 5 |
| 9 | -7.383 | 0.125556 | air |  |
| 10 | 16.689 | 2.170737 | 1.757 / 47.81 | element 6 |
| 11 | -16.689 | 5.315526 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The field is the one the patent names for the invention as a whole, not next to the table.
