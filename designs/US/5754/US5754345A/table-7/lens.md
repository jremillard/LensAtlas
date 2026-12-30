# Wide-angle camera lens for ultraviolet light, 10 elements, F/2.5

- lens: US5754345A/table-7
- source: US5754345A
- example: Embodiment 7, Table 7, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: quartz and fluorite, one index each
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.5
- half_field_deg: 41.9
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
- Half field: 41.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.922 | 0.373 | 1.4745 |  |
| 2 | 1.969 | 1.192 | air |  |
| 3 | 23.93 | 0.298 | 1.4745 |  |
| 4 | 2.127 | 2.029 | air |  |
| 5 | -128.6 | 1.054 | 1.4745 |  |
| 6 | -2.656 | 1.491 | air |  |
| 7 | infinity | 0.373 | 1.4745 | band pass filter |
| 8 | infinity | 0.373 | air |  |
| 9 | 4.541 | 0.439 | 1.4449 |  |
| 10 | -1.968 | 0.147 | air |  |
| 11 | -1.449 | 0.149 | 1.4745 |  |
| 12 | 32.51 | 0.758 | air |  |
| 13 | 2.164 | 0.337 | 1.4449 |  |
| 14 | -1.073 | 0.114 | air |  |
| 15 | -0.819 | 0.149 | 1.4745 |  |
| 16 | 1.325 | 0.127 | air |  |
| 17 | 1.856 | 0.399 | 1.4449 |  |
| 18 | -1.157 | 0.015 | air |  |
| 19 | 2.144 | 0.447 | 1.4449 |  |
| 20 | -1.124 | 0.165 | air |  |
| 21 | -0.933 | 0.149 | 1.4745 |  |
| 22 | 4.872 | 0.2 | air |  |
| 23 | infinity | 0.1 | 1.4745 | cover glass |
| 24 | infinity | 0.9295361 | air |  |

The material column has the index at 365 nm: 1.4745 is quartz, 1.4449 is fluorite.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_over_f1 | focal length divided by that of the first lens group, surfaces 1 to 12 |  | 0 |  | 0.011 | printed | Table 10 in text.md, expression (1) |
| f23_over_f2 | focal length of surfaces 13 to 24 divided by that of the second group, surfaces 13 to 18 |  | 0.74 |  | 0.011 | printed | Table 10 in text.md, expression (2) |
| f_over_fa | focal length divided by that of the lens of surfaces 13 to 14 |  | 0.6 |  | 0.011 | printed | Table 10 in text.md, expression (3) |
| f_over_fb | focal length divided by that of the lens of surfaces 15 to 16, without sign |  | 0.96 |  | 0.011 | printed | Table 10 in text.md, expression (4) |
| f_over_fc | focal length divided by that of the lens of surfaces 17 to 18 |  | 0.6 |  | 0.011 | printed | Table 10 in text.md, expression (5) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: not printed. The table gives 1 mm, so the lenses are scaled to 1.
- The materials are quartz (1.4745) and fluorite (1.4449), both clear in the ultraviolet.
- The patent gives no numbers for other colors next to the tables.
- Stop: the patent does not name one.
- Thickness 4 is printed as 2.629. With it the focal length is 0.93 instead of 1 as in the other
  tables and expression (1) does not fit; with 2.029 both fit. So it is taken for a misprint and
  corrected.
- The table was read by an AI from the text of the patent and traced before it was taken.
