# Projection lens, 5 elements, 1 mm, f/3

- lens: US6295166B1/table-ii
- source: US6295166B1
- example: Table II in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3
- half_field_deg: 10.9
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Projection lens for projection
type of television system". It has 5 elements with spherical surfaces only. The focal length is 1 mm
at f/3, with a half field of 10.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.3007 | 0.0932 | 1.6204 / 60.4 | element 1 |
| 2 | 0.6069 | 0.1576 | air |  |
| 3 | 0.4082 | 0.0789 | 1.6204 / 60.4 | element 2 |
| 4 | 5.2038 | 0.0639 | air |  |
| 5 | -0.2777 | 0.0201 | 1.8052 / 25.5 | element 3 |
| 6 | 0.4321 | 0.1421 | air |  |
| 7 | -0.7541 | 0.1059 | 1.67 / 47.2 | element 4 |
| 8 | -0.4968 | 0.0023 | air |  |
| 9 | 0.8614 | 0.0746 | 1.7015 / 41.1 | element 5 |
| 10 | -0.8225 | 0.054 | air |  |
| 11 | infinity | 0.3556 | 1.5163 / 64.1 | plate |
| 12 | infinity | 0.1474365 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table ii in text.md |
| F12 | focal length of surfaces 1 to 4 |  | 0.46 |  | 0.006 | printed | text below table II |
| F3 | focal length of element 3 |  | -0.21 |  | 0.006 | printed | text below table II |
| F5 | focal length of element 5 |  | 0.61 |  | 0.006 | printed | text below table II |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are given for a focal length of 1. This is not printed; the table gives 0.9991.
- The table begins with a flat surface R0 in front of the lens, 0.0836 before surface 1. It has no
  effect and is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
