# Wide angle lens, 6 elements, f/2.8

- lens: US4303315A/table-iii
- source: US4303315A
- example: TABLE III in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 2.8
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Vivitar Corporation from the patent "Compact wide angle lens". It has 6 elements
with spherical surfaces only. The focal length is 35 mm at f/2.8, with a half field of 31.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.09 | 2.75 | 1.607 / 56.7 | element 1 |
| 2 | 14.487 | 6.18 | air |  |
| 3 | 28.138 | 2.82 | 1.804 / 46.5 | element 2 |
| 4 | 616.422 | 7.27 | air |  |
| 5 | 48.374 | 6 | 1.691 / 54.7 | element 3 |
| 6 | -28.978 | 3.99 | air |  |
| 7 | -20.131 | 2.2 | 1.785 / 26.1 | element 4 |
| 8 | 50.479 | 1.73 | air |  |
| 9 | -22.131 | 1.91 | 1.804 / 46.5 | element 5 |
| 10 | -15.529 | 0.2 | air |  |
| 11 | 920.951 | 1.96 | 1.804 / 46.5 | element 6 |
| 12 | -41.861 | 39.52519 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 1.2 | printed | TABLE III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives a focal length of 35 mm for all tables, a round number. This table gives 36.08 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
