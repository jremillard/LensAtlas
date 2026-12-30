# Wide-angle camera lens for ultraviolet light, 10 elements, F/2.05

- lens: US5754345A/table-8
- source: US5754345A
- example: Embodiment 8, Table 8, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: quartz and fluorite, one index each
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.05
- half_field_deg: 41.7
- wavelength_um: 0.365
- reading: AI

## Description

A camera lens for ultraviolet to visible light by Fuji Photo Optical, from the patent "Wide angle
imaging lens". Its 10 lenses are made only of quartz and fluorite, which let ultraviolet light
through. A cover glass of the image sensor is part of the table.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The number in the material column is the index at the i line (365 nm). The patent gives no other
  index.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.51 | 0.341 | 1.4745 |  |
| 2 | 1.206 | 0.646 | air |  |
| 3 | 60.48 | 0.273 | 1.4745 |  |
| 4 | 1.46 | 0.945 | air |  |
| 5 | 9.194 | 0.507 | 1.4745 |  |
| 6 | -2.779 | 0.028 | air |  |
| 7 | 2.757 | 0.464 | 1.4449 |  |
| 8 | -2.316 | 0.669 | air |  |
| 9 | -1.618 | 0.136 | 1.4745 |  |
| 10 | -22.83 | 0 | air |  |
| 11 | 2.23 | 0.586 | 1.4449 |  |
| 12 | -0.879 | 0.023 | air |  |
| 13 | -0.816 | 0.15 | 1.4745 |  |
| 14 | 1.121 | 0.044 | air |  |
| 15 | 2.199 | 0.477 | 1.4449 |  |
| 16 | -1.341 | 0.014 | air |  |
| 17 | 1.56 | 0.511 | 1.4449 |  |
| 18 | -1.101 | 0.155 | air |  |
| 19 | -1.08 | 0.136 | 1.4745 |  |
| 20 | 44.03 | 0.2 | air |  |
| 21 | infinity | 0.1 | 1.4745 | cover glass |
| 22 | infinity | 0.7849918 | air |  |

The material column has the index at 365 nm: 1.4745 is quartz, 1.4449 is fluorite.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_over_f1 | focal length divided by that of the first lens group, surfaces 1 to 10 |  | 0 |  | 0.011 | printed | Table 10 in text.md, expression (1) |
| f23_over_f2 | focal length of surfaces 11 to 22 divided by that of the second group, surfaces 11 to 16 |  | 0.47 |  | 0.011 | printed | Table 10 in text.md, expression (2) |
| f_over_fa | focal length divided by that of the lens of surfaces 11 to 12 |  | 0.67 |  | 0.011 | printed | Table 10 in text.md, expression (3) |
| f_over_fb | focal length divided by that of the lens of surfaces 13 to 14, without sign |  | 1.03 |  | 0.011 | printed | Table 10 in text.md, expression (4) |
| f_over_fc | focal length divided by that of the lens of surfaces 15 to 16 |  | 0.51 |  | 0.011 | printed | Table 10 in text.md, expression (5) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: not printed. The table gives 0.9997 mm, so the lenses are scaled to 1.
- The materials are quartz (1.4745) and fluorite (1.4449), both clear in the ultraviolet.
- The patent gives no numbers for other colors next to the tables.
- Stop: the patent does not name one.
- The table was read by an AI from the text of the patent and traced before it was taken.
