# Camera lens for ultraviolet light, 9 elements, F/2.5

- lens: US5699202A/table-7
- source: US5699202A
- example: Embodiment 7, Table 7, in text.md
- type: camera lens
- elements: 9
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
lens". Its 9 lenses are made only of quartz and fluorite, which let ultraviolet light through. A
cover glass of the image sensor is part of the table.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The number in the material column is the index at the i line (365 nm). The patent gives no other
  index.

## System

- Object at infinity.
- Stop: 0.052 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.381 | 0.051 | 1.4745 |  |
| 2 | 1.104 | 0.168 | air |  |
| 3 | 2.076 | 0.234 | 1.4745 |  |
| 4 | -1.243 | 0.112 | air |  |
| 5 | 0.569 | 0.145 | 1.4449 |  |
| 6 | -1.368 | 0.104 | air |  |
| 7 | -0.686 | 0.039 | 1.4745 |  |
| 8 | 1.164 | 0.1 | air |  |
| 9 | -0.573 | 0.045 | 1.4745 |  |
| 10 | 0.453 | 0.006 | air |  |
| 11 | 0.459 | 0.144 | 1.4449 |  |
| 12 | -0.563 | 0.004 | air |  |
| 13 | 0.946 | 0.094 | 1.4449 |  |
| 14 | -0.894 | 0.004 | air |  |
| 15 | 0.588 | 0.117 | 1.4449 |  |
| 16 | -0.578 | 0.013 | air |  |
| 17 | -0.491 | 0.039 | 1.4745 |  |
| 18 | 0.462 | 0.07 | air |  |
| 19 | infinity | 0.1 | 1.4745 | cover glass |
| 20 | infinity | 0.6434568 | air |  |

The material column has the index at 365 nm: 1.4745 is quartz, 1.4449 is fluorite.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_over_f1 | focal length divided by that of surfaces 1 to 4 |  | -0.05 |  | 0.011 | printed | Table 10 in text.md, expression (7) |
| f_over_f2 | focal length divided by that of surfaces 5 to 12 |  | 0.17 |  | 0.011 | printed | Table 10 in text.md, expression (8) |
| f_over_f3 | focal length divided by that of surfaces 13 to 20 |  | 0.77 |  | 0.011 | printed | Table 10 in text.md, expression (9) |
| f_over_fa | focal length divided by that of surfaces 5 to 6 |  | 1.08 |  | 0.011 | printed | Table 10 in text.md, expression (10) |
| f_over_fb | focal length divided by that of surfaces 7 to 8, without sign |  | 1.11 |  | 0.011 | printed | Table 10 in text.md, expression (11) |
| f_over_fc | focal length divided by that of surfaces 9 to 10, without sign |  | 1.9 |  | 0.011 | printed | Table 10 in text.md, expression (12) |
| f_over_fd | focal length divided by that of surfaces 11 to 12 |  | 1.68 |  | 0.011 | printed | Table 10 in text.md, expression (13) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: not printed. The table gives 0.9989 mm, so the lenses are scaled to 1.
- The materials are quartz (1.4745) and fluorite (1.4449), both clear in the ultraviolet.
- The patent gives no numbers for other colors next to the tables.
- Stop: the text says only that it lies between the third and the fourth lens. The middle of that
  space is a choice.
- The table was read by an AI from the text of the patent and traced before it was taken.
