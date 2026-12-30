# Camera lens, 3 elements, 23.4 mm, f/8

- lens: US4109995A/table-1
- source: US4109995A
- example: Table 1 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.4
- f_number: 8
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Opcon Associates of Canada, Ltd. from the patent "Triplet with aspheric surfaces".
It has 3 elements with spherical surfaces only. The focal length is 23.4 mm at f/8, with a half
field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 2.211 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.426 | 1.8 | 1.49 / 57 | element 1 |
| 2 | 11.588 | 0.25 | air |  |
| 3 | 4.629 | 1.373 | 1.589 / 30.7 | element 2 |
| 4 | 2.663 | 4.422 | air |  |
| 5 | -6.971 | 1.854 | 1.49 / 57 | element 3 |
| 6 | -4.197 | 18.6 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.4 | mm | 0.1521 | printed | Table 1 in text.md |
| bf | paraxial focus from the last surface |  | 18.6 | mm | 0.2808 | printed | Table 1 in text.md |
| element_1 | focal length of element 1 |  | 18.96 | mm | 0.0758 | printed | Table 1 in text.md |
| element_2 | focal length of element 2 |  | -14.349 | mm | 0.0574 | printed | Table 1 in text.md |
| element_3 | focal length of element 3 |  | 17.605 | mm | 0.0704 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the stop between the two concave surfaces that face each other and prints no
  distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
