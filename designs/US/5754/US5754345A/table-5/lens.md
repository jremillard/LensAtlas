# Wide-angle camera lens for ultraviolet light, 10 elements, F/2.07

- lens: US5754345A/table-5
- source: US5754345A
- example: Embodiment 5, Table 5, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: quartz and fluorite, one index each
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.07
- half_field_deg: 46.4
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
- Half field: 46.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.526 | 0.398 | 1.4745 |  |
| 2 | 2.151 | 1.312 | air |  |
| 3 | 88.08 | 0.318 | 1.4745 |  |
| 4 | 2.206 | 2.521 | air |  |
| 5 | -68.94 | 1.113 | 1.4745 |  |
| 6 | -3.045 | 1.534 | air |  |
| 7 | infinity | 0.398 | 1.4745 | band pass filter |
| 8 | infinity | 0.398 | air |  |
| 9 | 4.596 | 0.541 | 1.4449 |  |
| 10 | -2.447 | 0.277 | air |  |
| 11 | -1.545 | 0.159 | 1.4745 |  |
| 12 | 63.72 | 0.175 | air |  |
| 13 | 2.212 | 0.684 | 1.4449 |  |
| 14 | -0.971 | 0.024 | air |  |
| 15 | -0.908 | 0.159 | 1.4745 |  |
| 16 | 1.372 | 0.045 | air |  |
| 17 | 2.023 | 0.557 | 1.4449 |  |
| 18 | -1.511 | 0.016 | air |  |
| 19 | 2.275 | 0.597 | 1.4449 |  |
| 20 | -1.242 | 0.2 | air |  |
| 21 | -1.089 | 0.159 | 1.4745 |  |
| 22 | 5.38 | 0.2 | air |  |
| 23 | infinity | 0.1 | 1.4745 | cover glass |
| 24 | infinity | 0.9511033 | air |  |

The material column has the index at 365 nm: 1.4745 is quartz, 1.4449 is fluorite.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_over_f1 | focal length divided by that of the first lens group, surfaces 1 to 12 |  | -0.05 |  | 0.011 | printed | Table 10 in text.md, expression (1) |
| f23_over_f2 | focal length of surfaces 13 to 24 divided by that of the second group, surfaces 13 to 18 |  | 0.69 |  | 0.011 | printed | Table 10 in text.md, expression (2) |
| f_over_fa | focal length divided by that of the lens of surfaces 13 to 14 |  | 0.62 |  | 0.011 | printed | Table 10 in text.md, expression (3) |
| f_over_fb | focal length divided by that of the lens of surfaces 15 to 16, without sign |  | 0.89 |  | 0.011 | printed | Table 10 in text.md, expression (4) |
| f_over_fc | focal length divided by that of the lens of surfaces 17 to 18 |  | 0.49 |  | 0.011 | printed | Table 10 in text.md, expression (5) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: not printed. The table gives 0.9995 mm, so the lenses are scaled to 1.
- The materials are quartz (1.4745) and fluorite (1.4449), both clear in the ultraviolet.
- The patent gives no numbers for other colors next to the tables.
- Stop: the patent does not name one.
- The table was read by an AI from the text of the patent and traced before it was taken.
