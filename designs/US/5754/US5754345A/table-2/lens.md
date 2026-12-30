# Wide-angle camera lens for ultraviolet light, 8 elements, F/2.54

- lens: US5754345A/table-2
- source: US5754345A
- example: Embodiment 2, Table 2, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: quartz and fluorite, one index each
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.54
- half_field_deg: 40.4
- wavelength_um: 0.365
- reading: AI

## Description

A camera lens for ultraviolet to visible light by Fuji Photo Optical, from the patent "Wide angle
imaging lens". Its 8 lenses are made only of quartz and fluorite, which let ultraviolet light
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
- Half field: 40.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -35.99 | 0.328 | 1.4745 |  |
| 2 | 1.306 | 1.155 | air |  |
| 3 | 98.31 | 0.8 | 1.4745 |  |
| 4 | -1.852 | 0.847 | air |  |
| 5 | -1.319 | 0.131 | 1.4745 |  |
| 6 | -5.435 | 0.463 | air |  |
| 7 | 1.736 | 0.565 | 1.4449 |  |
| 8 | -0.813 | 0.057 | air |  |
| 9 | -0.687 | 0.144 | 1.4745 |  |
| 10 | 1.183 | 0.013 | air |  |
| 11 | 1.432 | 0.525 | 1.4449 |  |
| 12 | -1.142 | 0.013 | air |  |
| 13 | 1.293 | 0.578 | 1.4449 |  |
| 14 | -1.137 | 0.194 | air |  |
| 15 | -0.906 | 0.131 | 1.4745 |  |
| 16 | 9.194 | 0.2 | air |  |
| 17 | infinity | 0.1 | 1.4745 | cover glass |
| 18 | infinity | 0.7405302 | air |  |

The material column has the index at 365 nm: 1.4745 is quartz, 1.4449 is fluorite.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_over_f1 | focal length divided by that of the first lens group, surfaces 1 to 6 |  | -0.38 |  | 0.011 | printed | Table 10 in text.md, expression (1) |
| f23_over_f2 | focal length of surfaces 7 to 18 divided by that of the second group, surfaces 7 to 12 |  | 0.59 |  | 0.011 | printed | Table 10 in text.md, expression (2) |
| f_over_fa | focal length divided by that of the lens of surfaces 7 to 8 |  | 0.75 |  | 0.011 | printed | Table 10 in text.md, expression (3) |
| f_over_fb | focal length divided by that of the lens of surfaces 9 to 10, without sign |  | 1.12 |  | 0.011 | printed | Table 10 in text.md, expression (4) |
| f_over_fc | focal length divided by that of the lens of surfaces 11 to 12 |  | 0.66 |  | 0.011 | printed | Table 10 in text.md, expression (5) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: not printed. The table gives 0.9996 mm, so the lenses are scaled to 1.
- The materials are quartz (1.4745) and fluorite (1.4449), both clear in the ultraviolet.
- The patent gives no numbers for other colors next to the tables.
- Stop: the patent does not name one.
- The table was read by an AI from the text of the patent and traced before it was taken.
