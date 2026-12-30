# Wide-angle camera lens for ultraviolet light, 10 elements, F/2.03

- lens: US5754345A/table-6
- source: US5754345A
- example: Embodiment 6, Table 6, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: quartz and fluorite, one index each
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.03
- half_field_deg: 42.5
- wavelength_um: 0.365
- reading: AI

## Description

A camera lens for ultraviolet to visible light by Fuji Photo Optical, from the patent "Wide angle
imaging lens". Its 10 lenses are made only of quartz and fluorite, which let ultraviolet light
through. A cover glass of the image sensor is part of the table, and so is a band pass filter behind
the third lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The number in the material column is the index at the i line (365 nm). The patent gives no other
  index.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.38 | 0.376 | 1.4745 |  |
| 2 | 2.045 | 1.163 | air |  |
| 3 | 16.08 | 0.301 | 1.4745 |  |
| 4 | 1.987 | 2.013 | air |  |
| 5 | 10.32 | 1.367 | 1.4745 |  |
| 6 | -2.826 | 0.474 | air |  |
| 7 | infinity | 0.376 | 1.4745 | band pass filter |
| 8 | infinity | 0.376 | air |  |
| 9 | 55.56 | 0.196 | 1.4745 |  |
| 10 | 1.385 | 0.175 | air |  |
| 11 | 2.009 | 0.652 | 1.4449 |  |
| 12 | -4.857 | 1.228 | air |  |
| 13 | 2.188 | 0.674 | 1.4449 |  |
| 14 | -1.11 | 0.097 | air |  |
| 15 | -0.86 | 0.15 | 1.4745 |  |
| 16 | 1.357 | 0.035 | air |  |
| 17 | 1.844 | 0.453 | 1.4449 |  |
| 18 | -1.198 | 0.015 | air |  |
| 19 | 2.523 | 0.421 | 1.4449 |  |
| 20 | -1.093 | 0.168 | air |  |
| 21 | -0.952 | 0.15 | 1.4745 |  |
| 22 | 3.668 | 0.2 | air |  |
| 23 | infinity | 0.1 | 1.4745 | cover glass |
| 24 | infinity | 0.886806 | air |  |

The material column has the index at 365 nm: 1.4745 is quartz, 1.4449 is fluorite.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_over_f1 | focal length divided by that of the first lens group, surfaces 1 to 12 |  | 0.07 |  | 0.011 | printed | Table 10 in text.md, expression (1) |
| f23_over_f2 | focal length of surfaces 13 to 24 divided by that of the second group, surfaces 13 to 18 |  | 0.8 |  | 0.011 | printed | Table 10 in text.md, expression (2) |
| f_over_fa | focal length divided by that of the lens of surfaces 13 to 14 |  | 0.57 |  | 0.011 | printed | Table 10 in text.md, expression (3) |
| f_over_fb | focal length divided by that of the lens of surfaces 15 to 16, without sign |  | 0.92 |  | 0.011 | printed | Table 10 in text.md, expression (4) |
| f_over_fc | focal length divided by that of the lens of surfaces 17 to 18 |  | 0.59 |  | 0.011 | printed | Table 10 in text.md, expression (5) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: not printed. The table gives 0.999 mm, so the lenses are scaled to 1.
- The materials are quartz (1.4745) and fluorite (1.4449), both clear in the ultraviolet.
- The patent gives no numbers for other colors next to the tables.
- Stop: the patent does not name one.
- The table was read by an AI from the text of the patent and traced before it was taken.
