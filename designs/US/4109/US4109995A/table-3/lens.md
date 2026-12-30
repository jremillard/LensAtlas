# Camera lens, 3 elements, 23 mm, f/8

- lens: US4109995A/table-3
- source: US4109995A
- example: Table 3 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23
- f_number: 8
- half_field_deg: 22
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Opcon Associates of Canada, Ltd. from the patent "Triplet with aspheric surfaces".
It has 3 elements with spherical surfaces only. The focal length is 23 mm at f/8, with a half field
of 22 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 2.516 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.261 | 1.869 | 1.49 / 57 | element 1 |
| 2 | 5.502 | 5.032 | air |  |
| 3 | -2.549 | 1.377 | 1.589 / 30.7 | element 2 |
| 4 | -3.929 | 0.124 | air |  |
| 5 | -12.852 | 1.899 | 1.49 / 57 | element 3 |
| 6 | -5.393 | 18.3 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23 | mm | 0.1495 | printed | Table 3 in text.md |
| bf | paraxial focus from the last surface |  | 18.3 | mm | 0.276 | printed | Table 3 in text.md |
| element_1 | focal length of element 1 |  | 25.72 | mm | 0.103 | printed | Table 3 in text.md |
| element_2 | focal length of element 2 |  | -19.523 | mm | 0.0781 | printed | Table 3 in text.md |
| element_3 | focal length of element 3 |  | 17.46 | mm | 0.0698 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the stop between the two concave surfaces that face each other and prints no
  distance.
- This lens is the reverse form: the patent numbers its surfaces from the image side. Here they are
  numbered from the object side, so surface 1 is R6 of the table with the opposite sign.
- The table prints R6 = 4.261 without a minus sign; the printed curvature C6 = -5.40 and focal
  length 25.72 of that element need -4.261.
- The table was read by an AI from the text of the patent and traced before it was taken.
