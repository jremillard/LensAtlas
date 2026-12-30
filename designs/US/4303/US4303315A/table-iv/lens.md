# Wide angle lens, 6 elements, f/2.8

- lens: US4303315A/table-iv
- source: US4303315A
- example: TABLE IV in text.md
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
| 1 | 96.553 | 2.75 | 1.613 / 58.6 | element 1 |
| 2 | 14.285 | 6.14 | air |  |
| 3 | 30.194 | 2.79 | 1.804 / 46.5 | element 2 |
| 4 | 309.279 | 7.69 | air |  |
| 5 | 38.95 | 6 | 1.694 / 53.3 | element 3 |
| 6 | -29.416 | 3.96 | air |  |
| 7 | -21.199 | 1.6 | 1.785 / 26.1 | element 4 |
| 8 | 41.987 | 1.93 | air |  |
| 9 | -21.026 | 1.96 | 1.804 / 46.5 | element 5 |
| 10 | -14.956 | 0.2 | air |  |
| 11 | 192.945 | 1.98 | 1.804 / 46.5 | element 6 |
| 12 | -51.526 | 39.53336 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 1.2 | printed | TABLE IV in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives a focal length of 35 mm for all tables, a round number. This table gives 35.72 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
