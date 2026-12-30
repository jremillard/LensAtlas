# Wide-angle camera lens for ultraviolet light, 10 elements, F/2.05

- lens: US5754345A/table-4
- source: US5754345A
- example: Embodiment 4, Table 4, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: quartz and fluorite, one index each
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.05
- half_field_deg: 41.3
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
- Half field: 41.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.567 | 0.354 | 1.4745 |  |
| 2 | 1.895 | 0.816 | air |  |
| 3 | 59.76 | 0.283 | 1.4745 |  |
| 4 | 1.941 | 1.726 | air |  |
| 5 | -123.8 | 0.82 | 1.4745 |  |
| 6 | -2.731 | 0.996 | air |  |
| 7 | 3.883 | 0.482 | 1.4449 |  |
| 8 | -2.16 | 0.205 | air |  |
| 9 | -1.422 | 0.142 | 1.4745 |  |
| 10 | 52.56 | 0.156 | air |  |
| 11 | 1.918 | 0.609 | 1.4449 |  |
| 12 | -0.872 | 0.018 | air |  |
| 13 | -0.82 | 0.156 | 1.4745 |  |
| 14 | 1.202 | 0.036 | air |  |
| 15 | 1.75 | 0.496 | 1.4449 |  |
| 16 | -1.351 | 0.014 | air |  |
| 17 | 1.927 | 0.531 | 1.4449 |  |
| 18 | -1.133 | 0.177 | air |  |
| 19 | -0.986 | 0.142 | 1.4745 |  |
| 20 | 4.711 | 0.2 | air |  |
| 21 | infinity | 0.1 | 1.4745 | cover glass |
| 22 | infinity | 0.8195362 | air |  |

The material column has the index at 365 nm: 1.4745 is quartz, 1.4449 is fluorite.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_over_f1 | focal length divided by that of the first lens group, surfaces 1 to 10 |  | -0.08 |  | 0.011 | printed | Table 10 in text.md, expression (1) |
| f23_over_f2 | focal length of surfaces 11 to 22 divided by that of the second group, surfaces 11 to 16 |  | 0.68 |  | 0.011 | printed | Table 10 in text.md, expression (2) |
| f_over_fa | focal length divided by that of the lens of surfaces 11 to 12 |  | 0.69 |  | 0.011 | printed | Table 10 in text.md, expression (3) |
| f_over_fb | focal length divided by that of the lens of surfaces 13 to 14, without sign |  | 1 |  | 0.011 | printed | Table 10 in text.md, expression (4) |
| f_over_fc | focal length divided by that of the lens of surfaces 15 to 16 |  | 0.56 |  | 0.011 | printed | Table 10 in text.md, expression (5) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: not printed. The table gives 1.001 mm, so the lenses are scaled to 1.
- The materials are quartz (1.4745) and fluorite (1.4449), both clear in the ultraviolet.
- The patent gives no numbers for other colors next to the tables.
- Stop: the patent does not name one.
- The table was read by an AI from the text of the patent and traced before it was taken.
