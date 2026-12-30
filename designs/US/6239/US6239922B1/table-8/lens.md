# Camera lens, 2 elements, 1.98 mm, f/5

- lens: US6239922B1/table-8
- source: US6239922B1
- example: Table 8, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.98
- f_number: 5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Objective lens". It has 2 elements with
spherical surfaces only. The focal length is 1.98 mm at f/5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.883 / 40.76 |  |
| 2 | infinity | 1 | 1.883 / 40.76 |  |
| 3 | infinity | 0.05 | air |  |
| 4 | 1.5896 | 1.2382 | 1.883 / 40.76 | element 1 |
| 5 | 1.3113 | 0.0492 | air |  |
| 6 | infinity | 0.03 | air | stop |
| 7 | infinity | 0.35 | 1.51633 / 40.76 |  |
| 8 | infinity | 0.05 | air |  |
| 9 | infinity | 0.35 | 1.51633 / 64.14 |  |
| 10 | infinity | 0.03 | air |  |
| 11 | infinity | 0.3974 | 1.883 / 64.14 | element 2 |
| 12 | -1.2362 | 0.4069 | air |  |
| 13 | infinity | 1 | 1.494 / 75 |  |
| 14 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 15 | infinity | -0.294845 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.98 | mm | 0.00792 | printed | lens table of Table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
