# Camera lens, 3 elements, 23.5 mm, f/8

- lens: US4109995A/table-2
- source: US4109995A
- example: Table 2 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.5
- f_number: 8
- half_field_deg: 22
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Opcon Associates of Canada, Ltd. from the patent "Triplet with aspheric surfaces".
It has 3 elements with spherical surfaces only. The focal length is 23.5 mm at f/8, with a half
field of 22 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 2.192 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.665 | 2.092 | 1.49 / 57 | element 1 |
| 2 | 11.576 | 0.143 | air |  |
| 3 | 4.711 | 1.524 | 1.589 / 30.7 | element 2 |
| 4 | 2.701 | 4.384 | air |  |
| 5 | -7.567 | 2.155 | 1.49 / 57 | element 3 |
| 6 | -4.371 | 18.3 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.5 | mm | 0.15275 | printed | Table 2 in text.md |
| bf | paraxial focus from the last surface |  | 18.3 | mm | 0.282 | printed | Table 2 in text.md |
| element_1 | focal length of element 1 |  | 20.24 | mm | 0.081 | printed | Table 2 in text.md |
| element_2 | focal length of element 2 |  | -14.92 | mm | 0.0597 | printed | Table 2 in text.md |
| element_3 | focal length of element 3 |  | 17.23 | mm | 0.0742 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the stop between the two concave surfaces that face each other and prints no
  distance.
- The text prints 25.5 mm for the focal length. The printed curvatures C = F / R (4.15, 2.03, 4.99
  ...) all give F = 23.5, and the table gives 23.58. So 23.5 is used.
- The table prints 14.90 for the index of element 3; 1.490 is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
