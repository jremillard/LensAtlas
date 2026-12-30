# Camera lens for ultraviolet light, 8 elements, F/2.5

- lens: US5699202A/table-6
- source: US5699202A
- example: Embodiment 6, Table 6, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: quartz and fluorite, one index each
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.5
- half_field_deg: 17.6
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
- Stop: 0.029 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.862 | 0.068 | 1.4745 |  |
| 2 | 0.597 | 0.263 | air |  |
| 3 | 0.41 | 0.111 | 1.4449 |  |
| 4 | infinity | 0.089 | air |  |
| 5 | -0.667 | 0.039 | 1.4745 |  |
| 6 | 1.036 | 0.058 | air |  |
| 7 | -0.659 | 0.042 | 1.4745 |  |
| 8 | 0.448 | 0.008 | air |  |
| 9 | 0.45 | 0.129 | 1.4449 |  |
| 10 | -0.542 | 0.004 | air |  |
| 11 | 0.671 | 0.098 | 1.4449 |  |
| 12 | -0.786 | 0.004 | air |  |
| 13 | 0.466 | 0.1 | 1.4449 |  |
| 14 | -0.984 | 0.024 | air |  |
| 15 | -0.513 | 0.039 | 1.4745 |  |
| 16 | 0.426 | 0.07 | air |  |
| 17 | infinity | 0.1 | 1.4745 | cover glass |
| 18 | infinity | 0.5590795 | air |  |

The material column has the index at 365 nm: 1.4745 is quartz, 1.4449 is fluorite.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_over_f1 | focal length divided by that of surfaces 1 to 2 |  | -0.22 |  | 0.011 | printed | Table 10 in text.md, expression (7) |
| f_over_f2 | focal length divided by that of surfaces 3 to 10 |  | 0.22 |  | 0.011 | printed | Table 10 in text.md, expression (8) |
| f_over_f3 | focal length divided by that of surfaces 11 to 18 |  | 1.01 |  | 0.011 | printed | Table 10 in text.md, expression (9) |
| f_over_fa | focal length divided by that of surfaces 3 to 4 |  | 1.09 |  | 0.011 | printed | Table 10 in text.md, expression (10) |
| f_over_fb | focal length divided by that of surfaces 5 to 6, without sign |  | 1.18 |  | 0.011 | printed | Table 10 in text.md, expression (11) |
| f_over_fc | focal length divided by that of surfaces 7 to 8, without sign |  | 1.8 |  | 0.011 | printed | Table 10 in text.md, expression (12) |
| f_over_fd | focal length divided by that of surfaces 9 to 10 |  | 1.74 |  | 0.011 | printed | Table 10 in text.md, expression (13) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: not printed. The table gives 1.003 mm, so the lenses are scaled to 1.
- The materials are quartz (1.4745) and fluorite (1.4449), both clear in the ultraviolet.
- The patent gives no numbers for other colors next to the tables.
- Stop: the text says only that it lies between the third and the fourth lens. The middle of that
  space is a choice.
- The table was read by an AI from the text of the patent and traced before it was taken.
