# Camera lens, 3 elements, 20 mm, f/3.7

- lens: US4109995A/table-9
- source: US4109995A
- example: Table 9 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20
- f_number: 3.7
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Opcon Associates of Canada, Ltd. from the patent "Triplet with aspheric surfaces".
It has 3 elements and 2 aspheric surfaces. The focal length is 20 mm at f/3.7, with a half field of
20 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 4.1965 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.243 | 0.851 | 1.49 / 57.9 | element 1 |
| 2 | 7.292 | 8.393 | air |  |
| 3 | -2.201 | 0.196 | 1.588 / 30.6 | element 2, asphere |
| 4 | -3.976 | 0 | air |  |
| 5 | -24.623 | 2.4 | 1.49 / 57.9 | element 3 |
| 6 | -3.509 | 16.4 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 3 | -0.4404 |
| 6 | -0.8897 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20 | mm | 0.13 | printed | Table 9 in text.md |
| bf | paraxial focus from the last surface |  | 16.4 | mm | 0.24 | printed | Table 9 in text.md |
| element_1 | focal length of element 1 |  | 33.42 | mm | 0.134 | printed | Table 9 in text.md |
| element_2 | focal length of element 2 |  | -8.73 | mm | 0.0349 | printed | Table 9 in text.md |
| element_3 | focal length of element 3 |  | 8.03 | mm | 0.0321 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the stop between the two concave surfaces that face each other and prints no
  distance.
- This lens is the reverse form: the patent numbers its surfaces from the image side. Here they are
  numbered from the object side, so surface 1 is R6 of the table with the opposite sign.
- The table prints a thickness of .916 for element 2. Used here: .196, as for the same element in
  tables X and XI. Then the focal length is 20.06 (printed 20.0), the image distance 16.43 (printed
  16.4) and the focal length of the element -8.7 as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
