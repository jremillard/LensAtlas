# Camera lens, 3 elements, 50 mm, f/3.5

- lens: US4109995A/table-7
- source: US4109995A
- example: Table 7 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50
- f_number: 3.5
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Opcon Associates of Canada, Ltd. from the patent "Triplet with aspheric surfaces".
It has 3 elements and 2 aspheric surfaces. The focal length is 50 mm at f/3.5, with a half field of
20 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 7.7505 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.91 | 5.462 | 1.49 / 57.9 | element 1, asphere |
| 2 | 39.48 | 0.25 | air |  |
| 3 | 9.995 | 1.5 | 1.59 / 30.7 | element 2 |
| 4 | 5.648 | 15.501 | air | asphere |
| 5 | -23.139 | 2.391 | 1.49 / 57.9 | element 3 |
| 6 | -11.564 | 34 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -0.635 |
| 4 | -0.322 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.325 | printed | Table 7 in text.md |
| bf | paraxial focus from the last surface |  | 34 | mm | 0.6 | printed | Table 7 in text.md |
| element_1 | focal length of element 1 |  | 28.95 | mm | 0.116 | printed | Table 7 in text.md |
| element_3 | focal length of element 3 |  | 44.18 | mm | 0.177 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the stop between the two concave surfaces that face each other and prints no
  distance.
- The table prints -29.90 for the focal length of element 2; its radii give -25.24. The number is
  not used.
- The table was read by an AI from the text of the patent and traced before it was taken.
