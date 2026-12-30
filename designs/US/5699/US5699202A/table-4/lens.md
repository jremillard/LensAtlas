# Camera lens for ultraviolet light, 7 elements, F/2.5

- lens: US5699202A/table-4
- source: US5699202A
- example: Embodiment 4, Table 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: quartz and fluorite, one index each
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.5
- half_field_deg: 17.4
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
- Stop: 0.045 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.447 | 0.113 | 1.4449 |  |
| 2 | -0.745 | 0.039 | 1.4745 |  |
| 3 | 1.111 | 0.09 | air |  |
| 4 | -0.437 | 0.039 | 1.4745 |  |
| 5 | 0.43 | 0.009 | air |  |
| 6 | 0.448 | 0.178 | 1.4449 |  |
| 7 | -0.59 | 0.004 | air |  |
| 8 | 0.81 | 0.096 | 1.4449 |  |
| 9 | -0.734 | 0.004 | air |  |
| 10 | 0.753 | 0.1 | 1.4449 |  |
| 11 | -1.236 | 0.063 | air |  |
| 12 | -0.471 | 0.118 | 1.4745 |  |
| 13 | 0.503 | 0.07 | air |  |
| 14 | infinity | 0.1 | 1.4745 | cover glass |
| 15 | infinity | 0.3514238 | air |  |

The material column has the index at 365 nm: 1.4745 is quartz, 1.4449 is fluorite.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_over_f1 | focal length divided by that of surfaces 1 to 7 |  | 0.27 |  | 0.011 | printed | Table 9 in text.md, expression (1) |
| f_over_f2 | focal length divided by that of surfaces 8 to 15 |  | 0.71 |  | 0.011 | printed | Table 9 in text.md, expression (2) |
| f_over_fa | focal length divided by that of surfaces 1 to 2 in air |  | 1.55 |  | 0.011 | printed | Table 9 in text.md, expression (3) |
| f_over_fb | focal length divided by that of surfaces 2 to 3 in air, without sign |  | 1.07 |  | 0.011 | printed | Table 9 in text.md, expression (4) |
| f_over_fc | focal length divided by that of surfaces 4 to 5 in air, without sign |  | 2.22 |  | 0.011 | printed | Table 9 in text.md, expression (5) |
| f_over_fd | focal length divided by that of surfaces 6 to 7 in air |  | 1.66 |  | 0.011 | printed | Table 9 in text.md, expression (6) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: not printed. The table gives 1.002 mm, so the lenses are scaled to 1.
- The materials are quartz (1.4745) and fluorite (1.4449), both clear in the ultraviolet.
- The patent gives no numbers for other colors next to the tables.
- Stop: the text says only that it lies between the second and the third lens. The middle of that
  space is a choice.
- The table was read by an AI from the text of the patent and traced before it was taken.
