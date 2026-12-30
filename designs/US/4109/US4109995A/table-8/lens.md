# Camera lens, 3 elements, 23 mm, f/8

- lens: US4109995A/table-8
- source: US4109995A
- example: Table 8 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, conic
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
It has 3 elements and 1 aspheric surface. The focal length is 23 mm at f/8, with a half field of 22
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 2.7125 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.991 | 1.188 | 1.49 / 57 | element 1 |
| 2 | 5.834 | 5.425 | air |  |
| 3 | -2.435 | 0.749 | 1.589 / 30.7 | element 2 |
| 4 | -4.747 | 0.124 | air |  |
| 5 | -12.374 | 2.809 | 1.49 / 47 | element 3 |
| 6 | -4.159 | 18.3 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 6 | -0.2392 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23 | mm | 0.1495 | printed | Table 8 in text.md |
| bf | paraxial focus from the last surface |  | 18.3 | mm | 0.276 | printed | Table 8 in text.md |
| element_1 | focal length of element 1 |  | 21.22 | mm | 0.0849 | printed | Table 8 in text.md |
| element_2 | focal length of element 2 |  | -9.63 | mm | 0.0385 | printed | Table 8 in text.md |
| element_3 | focal length of element 3 |  | 11.45 | mm | 0.0553 | printed | Table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the stop between the two concave surfaces that face each other and prints no
  distance.
- This lens is the reverse form: the patent numbers its surfaces from the image side. Here they are
  numbered from the object side, so surface 1 is R6 of the table with the opposite sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
