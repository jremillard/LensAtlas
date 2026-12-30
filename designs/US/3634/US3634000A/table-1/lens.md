# Camera lens, 11 elements, 1 mm, f/5.6

- lens: US3634000A/table-1
- source: US3634000A
- example: Table I in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.6
- half_field_deg: 60.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by VEB Carl Zeiss Jena from the patent "Wide-angle lens comprising eight components".
It has 11 elements with spherical surfaces only. The focal length is 1 mm at f/5.6, with a half
field of 60.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.030905 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.29775 | 0.06828 | 1.51633 / 64 | element 1 |
| 2 | 0.61125 | 0.21736 | air |  |
| 3 | 0.89057 | 0.05678 | 1.51633 / 64 | element 2 |
| 4 | 0.43467 | 0.28924 | air |  |
| 5 | 0.52622 | 0.31583 | 1.67786 / 55.5 | element 3 |
| 6 | -0.63863 | 0.01869 | 1.60562 / 43.9 | element 4 |
| 7 | 0.27184 | 0.00489 | air |  |
| 8 | 0.2828 | 0.12722 | 1.55115 / 49.6 | element 5 |
| 9 | 28.73676 | 0.06181 | air |  |
| 10 | 4.87763 | 0.12794 | 1.55361 / 51.4 | element 6 |
| 11 | -0.29168 | 0.00331 | air |  |
| 12 | -0.2828 | 0.01869 | 1.61293 / 37 | element 7 |
| 13 | 0.56805 | 0.15238 | 1.66446 / 35.9 | element 8 |
| 14 | -5.11339 | 0.11788 | 1.67786 / 55.5 | element 9 |
| 15 | -0.62426 | 0.27429 | air |  |
| 16 | -0.44284 | 0.05247 | 1.72825 / 28.3 | element 10 |
| 17 | -0.70771 | 0.20744 | air |  |
| 18 | -0.53779 | 0.06397 | 1.58913 / 61.2 | element 11 |
| 19 | -0.90718 | 0.3160087 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the table calls this space the diaphragm space.
- The table was read by an AI from the text of the patent and traced before it was taken.
