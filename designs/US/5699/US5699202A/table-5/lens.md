# Camera lens for ultraviolet light, 7 elements, F/2.5

- lens: US5699202A/table-5
- source: US5699202A
- example: Embodiment 5, Table 5, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: quartz and fluorite, one index each
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.5
- half_field_deg: 17.7
- wavelength_um: 0.365
- reading: AI

## Description

A camera lens for ultraviolet to visible light by Fuji Photo Optical, from the patent "Imaging
lens". Its 7 lenses are made only of quartz and fluorite, which let ultraviolet light through. A
cover glass of the image sensor is part of the table.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The number in the material column is the index at the i line (365 nm). The patent gives no other
  index.

## System

- Object at infinity.
- Stop: 0.0405 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.381 | 0.101 | 1.4449 |  |
| 2 | -30.69 | 0.02 | air |  |
| 3 | -1.388 | 0.039 | 1.4745 |  |
| 4 | 0.583 | 0.081 | air |  |
| 5 | -0.458 | 0.039 | 1.4745 |  |
| 6 | 0.463 | 0.014 | air |  |
| 7 | 0.478 | 0.134 | 1.4449 |  |
| 8 | -0.525 | 0.004 | air |  |
| 9 | 0.61 | 0.104 | 1.4449 |  |
| 10 | -0.771 | 0.004 | air |  |
| 11 | 0.482 | 0.096 | 1.4449 |  |
| 12 | -1.234 | 0.029 | air |  |
| 13 | -0.504 | 0.039 | 1.4745 |  |
| 14 | 0.42 | 0.07 | air |  |
| 15 | infinity | 0.1 | 1.4745 | cover glass |
| 16 | infinity | 0.5211341 | air |  |

The material column has the index at 365 nm: 1.4745 is quartz, 1.4449 is fluorite.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_over_f1 | focal length divided by that of surfaces 1 to 8 |  | 0.04 |  | 0.011 | printed | Table 9 in text.md, expression (1) |
| f_over_f2 | focal length divided by that of surfaces 9 to 16 |  | 0.98 |  | 0.011 | printed | Table 9 in text.md, expression (2) |
| f_over_fa | focal length divided by that of surfaces 1 to 2 |  | 1.18 |  | 0.011 | printed | Table 9 in text.md, expression (3) |
| f_over_fb | focal length divided by that of surfaces 3 to 4, without sign |  | 1.16 |  | 0.011 | printed | Table 9 in text.md, expression (4) |
| f_over_fc | focal length divided by that of surfaces 5 to 6, without sign |  | 2.09 |  | 0.011 | printed | Table 9 in text.md, expression (5) |
| f_over_fd | focal length divided by that of surfaces 7 to 8 |  | 1.71 |  | 0.011 | printed | Table 9 in text.md, expression (6) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: not printed. The table gives 1.003 mm, so the lenses are scaled to 1.
- The materials are quartz (1.4745) and fluorite (1.4449), both clear in the ultraviolet.
- The patent gives no numbers for other colors next to the tables.
- Stop: the text says only that it lies between the second and the third lens. The middle of that
  space is a choice.
- The table was read by an AI from the text of the patent and traced before it was taken.
