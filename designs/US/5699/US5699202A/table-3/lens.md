# Camera lens for ultraviolet light, 6 elements, F/2.5

- lens: US5699202A/table-3
- source: US5699202A
- example: Embodiment 3, Table 3, in text.md
- type: camera lens
- elements: 6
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
lens". Its 6 lenses are made only of quartz and fluorite, which let ultraviolet light through. A
cover glass of the image sensor is part of the table.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The number in the material column is the index at the i line (365 nm). The patent gives no other
  index.

## System

- Object at infinity.
- Stop: 0.0265 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.427 | 0.108 | 1.4449 |  |
| 2 | -1.084 | 0.009 | air |  |
| 3 | -0.918 | 0.039 | 1.4745 |  |
| 4 | 1.984 | 0.053 | air |  |
| 5 | -0.568 | 0.039 | 1.4745 |  |
| 6 | 0.341 | 0.02 | air |  |
| 7 | 0.387 | 0.191 | 1.4449 |  |
| 8 | -0.47 | 0.073 | air |  |
| 9 | 0.501 | 0.235 | 1.4449 |  |
| 10 | -0.557 | 0.066 | air |  |
| 11 | -0.349 | 0.039 | 1.4745 |  |
| 12 | 0.763 | 0.07 | air |  |
| 13 | infinity | 0.1 | 1.4745 | cover glass |
| 14 | infinity | 0.3061385 | air |  |

The material column has the index at 365 nm: 1.4745 is quartz, 1.4449 is fluorite.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_over_f1 | focal length divided by that of surfaces 1 to 8 |  | 0.7 |  | 0.011 | printed | Table 9 in text.md, expression (1) |
| f_over_f2 | focal length divided by that of surfaces 9 to 14 |  | 0.09 |  | 0.011 | printed | Table 9 in text.md, expression (2) |
| f_over_fa | focal length divided by that of surfaces 1 to 2 |  | 1.42 |  | 0.011 | printed | Table 9 in text.md, expression (3) |
| f_over_fb | focal length divided by that of surfaces 3 to 4, without sign |  | 0.76 |  | 0.011 | printed | Table 9 in text.md, expression (4) |
| f_over_fc | focal length divided by that of surfaces 5 to 6, without sign |  | 2.26 |  | 0.011 | printed | Table 9 in text.md, expression (5) |
| f_over_fd | focal length divided by that of surfaces 7 to 8 |  | 1.95 |  | 0.012 | printed | Table 9 in text.md, expression (6) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: not printed. The table gives 1.005 mm, so the lenses are scaled to 1.
- The materials are quartz (1.4745) and fluorite (1.4449), both clear in the ultraviolet.
- The patent gives no numbers for other colors next to the tables.
- Stop: the text says only that it lies between the second and the third lens. The middle of that
  space is a choice.
- The table was read by an AI from the text of the patent and traced before it was taken.
