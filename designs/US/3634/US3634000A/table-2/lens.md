# Camera lens, 12 elements, 1 mm, f/5.6

- lens: US3634000A/table-2
- source: US3634000A
- example: Table II in text.md
- type: camera lens
- elements: 12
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
It has 12 elements with spherical surfaces only. The focal length is 1 mm at f/5.6, with a half
field of 60.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.031045 behind surface 10, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.40773 | 0.06773 | 1.52088 / 60.2 | element 1 |
| 2 | 0.64601 | 0.15506 | air |  |
| 3 | 0.8093 | 0.05644 | 1.61272 / 58.6 | element 2 |
| 4 | 0.44316 | 0.30661 | air |  |
| 5 | 0.53348 | 0.11958 | 1.6668 / 33.1 | element 3 |
| 6 | 1.1622 | 0.22175 | 1.66755 / 41.9 | element 4 |
| 7 | -0.58504 | 0.01693 | 1.61659 / 36.6 | element 5 |
| 8 | 0.26232 | 0.00815 | air |  |
| 9 | 0.2768 | 0.12996 | 1.55232 / 63.5 | element 6 |
| 10 | -7.5015 | 0.06209 | air |  |
| 11 | 9.08195 | 0.13175 | 1.56384 / 60.7 | element 7 |
| 12 | -0.29219 | 0.00264 | air |  |
| 13 | -0.28565 | 0.01693 | 1.58215 / 42 | element 8 |
| 14 | 0.5755 | 0.13957 | 1.65128 / 38.3 | element 9 |
| 15 | 25.53558 | 0.12504 | 1.64328 / 47.8 | element 10 |
| 16 | -0.66308 | 0.28465 | air |  |
| 17 | -0.43336 | 0.05193 | 1.72342 / 38 | element 11 |
| 18 | -0.65051 | 0.19993 | air |  |
| 19 | -0.52868 | 0.06435 | 1.52944 / 51.8 | element 12 |
| 20 | -1.08893 | 0.3101518 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the table calls this space the diaphragm space.
- The table was read by an AI from the text of the patent and traced before it was taken.
