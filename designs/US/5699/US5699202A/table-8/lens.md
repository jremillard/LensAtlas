# Camera lens for ultraviolet light, 8 elements, F/2.5

- lens: US5699202A/table-8
- source: US5699202A
- example: Embodiment 8, Table 8, in text.md
- type: camera lens
- elements: 8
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
lens". Its 8 lenses are made only of quartz and fluorite, which let ultraviolet light through. A
cover glass of the image sensor is part of the table.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The number in the material column is the index at the i line (365 nm). The patent gives no other
  index.

## System

- Object at infinity.
- Stop: 0.002 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.121 | 0.069 | 1.4745 |  |
| 2 | 3.034 | 0.202 | air |  |
| 3 | 3.356 | 0.185 | 1.4745 |  |
| 4 | -2.993 | 0.16 | air |  |
| 5 | 0.476 | 0.143 | 1.4449 |  |
| 6 | -0.916 | 0.004 | air |  |
| 7 | -2.7 | 0.039 | 1.4745 |  |
| 8 | infinity | 0.074 | air |  |
| 9 | -0.438 | 0.087 | 1.4745 |  |
| 10 | 0.38 | 0.007 | air |  |
| 11 | 0.386 | 0.171 | 1.4449 |  |
| 12 | -0.428 | 0.004 | air |  |
| 13 | 0.469 | 0.106 | 1.4449 |  |
| 14 | -0.847 | 0.027 | air |  |
| 15 | -0.451 | 0.084 | 1.4745 |  |
| 16 | 0.461 | 0.07 | air |  |
| 17 | infinity | 0.1 | 1.4745 | cover glass |
| 18 | infinity | 0.5347072 | air |  |

The material column has the index at 365 nm: 1.4745 is quartz, 1.4449 is fluorite.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_over_f1 | focal length divided by that of surfaces 1 to 4 |  | -0.23 |  | 0.011 | printed | Table 10 in text.md, expression (7) |
| f_over_f2 | focal length divided by that of surfaces 5 to 12 |  | 1.06 |  | 0.011 | printed | Table 10 in text.md, expression (8) |
| f_over_f3 | focal length divided by that of surfaces 13 to 18 |  | -0.39 |  | 0.011 | printed | Table 10 in text.md, expression (9) |
| f_over_fa | focal length divided by that of surfaces 5 to 6 |  | 1.38 |  | 0.011 | printed | Table 10 in text.md, expression (10) |
| f_over_fb | focal length divided by that of surfaces 7 to 8, without sign |  | 0.18 |  | 0.011 | printed | Table 10 in text.md, expression (11) |
| f_over_fc | focal length divided by that of surfaces 9 to 10, without sign |  | 2.41 |  | 0.011 | printed | Table 10 in text.md, expression (12) |
| f_over_fd | focal length divided by that of surfaces 11 to 12 |  | 2.05 |  | 0.011 | printed | Table 10 in text.md, expression (13) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: not printed. The table gives 1.002 mm, so the lenses are scaled to 1.
- The materials are quartz (1.4745) and fluorite (1.4449), both clear in the ultraviolet.
- The patent gives no numbers for other colors next to the tables.
- Stop: the text says only that it lies between the third and the fourth lens. The middle of that
  space is a choice.
- Thickness 2 is printed as 0.020 in this patent and as 0.202 in US5798874A, which has the same
  tables. Only 0.202 gives the focal length 1 and the printed expressions, so it is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
