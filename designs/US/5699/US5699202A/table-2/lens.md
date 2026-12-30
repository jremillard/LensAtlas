# Camera lens for ultraviolet light, 7 elements, F/2.5

- lens: US5699202A/table-2
- source: US5699202A
- example: Embodiment 2, Table 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: quartz and fluorite, one index each
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.5
- half_field_deg: 17.3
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
- Stop: 0.0335 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.47 | 0.107 | 1.4449 |  |
| 2 | -0.837 | 0.006 | air |  |
| 3 | -0.851 | 0.039 | 1.4745 |  |
| 4 | 1.329 | 0.067 | air |  |
| 5 | -0.426 | 0.052 | 1.4745 |  |
| 6 | 0.444 | 0.194 | 1.4449 |  |
| 7 | -0.578 | 0.004 | air |  |
| 8 | 0.901 | 0.09 | 1.4449 |  |
| 9 | -0.744 | 0.004 | air |  |
| 10 | 0.806 | 0.128 | 1.4449 |  |
| 11 | -1.42 | 0.062 | air |  |
| 12 | -0.489 | 0.118 | 1.4745 |  |
| 13 | 0.546 | 0.07 | air |  |
| 14 | infinity | 0.1 | 1.4745 | cover glass |
| 15 | infinity | 0.3384414 | air |  |

The material column has the index at 365 nm: 1.4745 is quartz, 1.4449 is fluorite.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_over_f1 | focal length divided by that of surfaces 1 to 7 |  | 0.31 |  | 0.011 | printed | Table 9 in text.md, expression (1) |
| f_over_f2 | focal length divided by that of surfaces 8 to 15 |  | 0.64 |  | 0.011 | printed | Table 9 in text.md, expression (2) |
| f_over_fa | focal length divided by that of surfaces 1 to 2 in air |  | 1.44 |  | 0.011 | printed | Table 9 in text.md, expression (3) |
| f_over_fb | focal length divided by that of surfaces 3 to 4 in air, without sign |  | 0.92 |  | 0.011 | printed | Table 9 in text.md, expression (4) |
| f_over_fc | focal length divided by that of surfaces 5 to 6 in air, without sign |  | 2.23 |  | 0.011 | printed | Table 9 in text.md, expression (5) |
| f_over_fd | focal length divided by that of surfaces 6 to 7 in air |  | 1.67 |  | 0.011 | printed | Table 9 in text.md, expression (6) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: not printed. The table gives 0.9998 mm, so the lenses are scaled to 1.
- The materials are quartz (1.4745) and fluorite (1.4449), both clear in the ultraviolet.
- The patent gives no numbers for other colors next to the tables.
- Stop: the text says only that it lies between the second and the third lens. The middle of that
  space is a choice.
- The table was read by an AI from the text of the patent and traced before it was taken.
