# Wide-angle camera lens for ultraviolet light, 8 elements, F/2.57

- lens: US5754345A/table-1
- source: US5754345A
- example: Embodiment 1, Table 1, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: quartz and fluorite, one index each
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.57
- half_field_deg: 40.5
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
- Half field: 40.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.47 | 0.333 | 1.4745 |  |
| 2 | 1.246 | 0.71 | air |  |
| 3 | -8.003 | 0.68 | 1.4745 |  |
| 4 | -1.881 | 0.748 | air |  |
| 5 | -1.42 | 0.133 | 1.4745 |  |
| 6 | -5.41 | 0.2 | air |  |
| 7 | 1.975 | 0.645 | 1.4449 |  |
| 8 | -0.767 | 0.07 | air |  |
| 9 | -0.612 | 0.133 | 1.4745 |  |
| 10 | 1.211 | 0.034 | air |  |
| 11 | 1.628 | 0.573 | 1.4449 |  |
| 12 | -0.934 | 0.013 | air |  |
| 13 | 1.342 | 0.587 | 1.4449 |  |
| 14 | -1.139 | 0.197 | air |  |
| 15 | -0.896 | 0.133 | 1.4745 |  |
| 16 | -10.97 | 0.2 | air |  |
| 17 | infinity | 0.1 | 1.4745 | cover glass |
| 18 | infinity | 0.8179068 | air |  |

The material column has the index at 365 nm: 1.4745 is quartz, 1.4449 is fluorite.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_over_f1 | focal length divided by that of the first lens group, surfaces 1 to 6 |  | -0.44 |  | 0.011 | printed | Table 10 in text.md, expression (1) |
| f23_over_f2 | focal length of surfaces 7 to 18 divided by that of the second group, surfaces 7 to 12 |  | 0.56 |  | 0.011 | printed | Table 10 in text.md, expression (2) |
| f_over_fa | focal length divided by that of the lens of surfaces 7 to 8 |  | 0.75 |  | 0.011 | printed | Table 10 in text.md, expression (3) |
| f_over_fb | focal length divided by that of the lens of surfaces 9 to 10, without sign |  | 1.2 |  | 0.011 | printed | Table 10 in text.md, expression (4) |
| f_over_fc | focal length divided by that of the lens of surfaces 11 to 12 |  | 0.7 |  | 0.011 | printed | Table 10 in text.md, expression (5) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: not printed. The table gives 1.001 mm, so the lenses are scaled to 1.
- The materials are quartz (1.4745) and fluorite (1.4449), both clear in the ultraviolet.
- The patent gives no numbers for other colors next to the tables.
- Stop: the patent does not name one.
- The table was read by an AI from the text of the patent and traced before it was taken.
