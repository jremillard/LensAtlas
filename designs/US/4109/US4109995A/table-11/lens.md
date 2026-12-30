# Camera lens, 3 elements, 20 mm, f/3.7

- lens: US4109995A/table-11
- source: US4109995A
- example: Table 11 in text.md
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
It has 3 elements and 3 aspheric surfaces. The focal length is 20 mm at f/3.7, with a half field of
20 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 4.376 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.16 | 0.851 | 1.49 / 57.9 | element 1 |
| 2 | 6.793 | 8.752 | air |  |
| 3 | -1.905 | 0.196 | 1.588 / 30.6 | element 2, asphere |
| 4 | -3.314 | 0 | air | asphere |
| 5 | -25.211 | 2.4 | 1.49 / 57.9 | element 3 |
| 6 | -3.326 | 17.2 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 3 | -0.5736 |
| 4 | -0.2499 |
| 6 | -1.0895 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20 | mm | 0.13 | printed | Table 11 in text.md |
| bf | paraxial focus from the last surface |  | 17.2 | mm | 0.24 | printed | Table 11 in text.md |
| element_1 | focal length of element 1 |  | 37.32 | mm | 0.149 | printed | Table 11 in text.md |
| element_2 | focal length of element 2 |  | -8.02 | mm | 0.0321 | printed | Table 11 in text.md |
| element_3 | focal length of element 3 |  | 7.53 | mm | 0.0301 | printed | Table 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the stop between the two concave surfaces that face each other and prints no
  distance.
- This lens is the reverse form: the patent numbers its surfaces from the image side. Here they are
  numbered from the object side, so surface 1 is R6 of the table with the opposite sign.
- The table prints K = 1.0895 for S1. Used here: -1.0895. All other strong first surfaces of the
  patent have a minus sign there, and with plus the light does not meet at all.
- With all numbers as printed the light at the edge of the beam still misses the focus by 0.6 mm
  along the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
