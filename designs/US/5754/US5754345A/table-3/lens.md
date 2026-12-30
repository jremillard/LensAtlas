# Wide-angle camera lens for ultraviolet light, 9 elements, F/2.42

- lens: US5754345A/table-3
- source: US5754345A
- example: Embodiment 3, Table 3, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: quartz and fluorite, one index each
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.42
- half_field_deg: 41.8
- wavelength_um: 0.365
- reading: AI

## Description

A camera lens for ultraviolet to visible light by Fuji Photo Optical, from the patent "Wide angle
imaging lens". Its 9 lenses are made only of quartz and fluorite, which let ultraviolet light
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
- Half field: 41.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.388 | 0.334 | 1.4745 |  |
| 2 | 1.69 | 0.65 | air |  |
| 3 | 13.26 | 0.267 | 1.4745 |  |
| 4 | 1.675 | 1.324 | air |  |
| 5 | 6.699 | 0.505 | 1.4745 |  |
| 6 | -2.426 | 0.707 | air |  |
| 7 | -1.371 | 0.133 | 1.4745 |  |
| 8 | -10.26 | 0.606 | air |  |
| 9 | 1.67 | 0.574 | 1.4449 |  |
| 10 | -0.877 | 0.043 | air |  |
| 11 | -0.785 | 0.147 | 1.4745 |  |
| 12 | 1.104 | 0.029 | air |  |
| 13 | 1.468 | 0.467 | 1.4449 |  |
| 14 | -1.377 | 0.013 | air |  |
| 15 | 1.366 | 0.501 | 1.4449 |  |
| 16 | -1.089 | 0.127 | air |  |
| 17 | -0.998 | 0.133 | 1.4745 |  |
| 18 | 5.881 | 0.2 | air |  |
| 19 | infinity | 0.1 | 1.4745 | cover glass |
| 20 | infinity | 1.372083 | air |  |

The material column has the index at 365 nm: 1.4745 is quartz, 1.4449 is fluorite.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_over_f1 | focal length divided by that of the first lens group, surfaces 1 to 8 |  | -0.55 |  | 0.011 | printed | Table 10 in text.md, expression (1) |
| f23_over_f2 | focal length of surfaces 9 to 20 divided by that of the second group, surfaces 9 to 14 |  | 0.6 |  | 0.011 | printed | Table 10 in text.md, expression (2) |
| f_over_fa | focal length divided by that of the lens of surfaces 9 to 10 |  | 0.72 |  | 0.011 | printed | Table 10 in text.md, expression (3) |
| f_over_fb | focal length divided by that of the lens of surfaces 11 to 12, without sign |  | 1.06 |  | 0.011 | printed | Table 10 in text.md, expression (4) |
| f_over_fc | focal length divided by that of the lens of surfaces 13 to 14 |  | 0.6 |  | 0.011 | printed | Table 10 in text.md, expression (5) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: not printed. The table gives 1 mm, so the lenses are scaled to 1.
- The materials are quartz (1.4745) and fluorite (1.4449), both clear in the ultraviolet.
- The patent gives no numbers for other colors next to the tables.
- Stop: the patent does not name one.
- The table was read by an AI from the text of the patent and traced before it was taken.
