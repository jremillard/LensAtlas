# Camera lens, 8 elements, 3.51 mm, f/1.4

- lens: US5625497A/table-5
- source: US5625497A
- example: Table 5 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.51
- f_number: 1.4
- half_field_deg: 43.4
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Retrofocus type standard lens
and wide angle lens". It has 8 elements with spherical surfaces only. The focal length is 3.51 mm at
f/1.4, with a half field of 43.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.715 | 0.9 | 1.883 / 40.8 | element 1 |
| 2 | 4.094 | 3 | air |  |
| 3 | 53.677 | 0.7 | 1.60311 / 60.7 | element 2 |
| 4 | 5.267 | 1.02 | air |  |
| 5 | 34.434 | 1.88 | 1.83481 / 42.7 | element 3 |
| 6 | -11.89 | 0.42 | air |  |
| 7 | 7.506 | 2.42 | 1.7725 / 49.6 | element 4 |
| 8 | -9.699 | 0.7 | air |  |
| 9 | infinity | 1.66 | air | stop |
| 10 | -4.732 | 0.7 | 1.84666 / 23.8 | element 5 |
| 11 | 6.704 | 0.17 | air |  |
| 12 | 18.734 | 2.27 | 1.7725 / 49.6 | element 6 |
| 13 | -4.847 | 0.1 | air |  |
| 14 | 9.428 | 3.04 | 1.7725 / 49.6 | element 7 |
| 15 | -24.851 | 2.56 | air |  |
| 16 | infinity | 1.29 | 1.51633 / 64.1 | element 8 |
| 17 | infinity | 0.001067429 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.51 | mm | 0.014 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies on the last plane, as the printed f_BP = 0 says.
- The table was read by an AI from the text of the patent and traced before it was taken.
