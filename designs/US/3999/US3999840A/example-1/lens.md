# Camera lens, 12 elements, 14.3 mm, f/2.8

- lens: US3999840A/example-1
- source: US3999840A
- example: Example 1 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.3
- f_number: 2.8
- half_field_deg: 57.1
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Wide angle objective having a non-spherical
surface". It has 12 elements and 1 aspheric surface. The focal length is 14.3 mm at f/2.8, with a
half field of 57.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.5 behind surface 13, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 258.129 | 5 | 1.60311 / 60.7 | element 1, asphere |
| 2 | 29.288 | 22.654 | air |  |
| 3 | 78.025 | 2.5 | 1.7725 / 49.6 | element 2 |
| 4 | 24.556 | 12.425 | air |  |
| 5 | 43.108 | 7 | 1.72151 / 29.2 | element 3 |
| 6 | -78.363 | 8.744 | 1.62041 / 60.3 | element 4 |
| 7 | infinity | 1.5 | air |  |
| 8 | infinity | 1.8 | 1.51633 / 64.1 | element 5 |
| 9 | infinity | 0.5 | air |  |
| 10 | 24.566 | 1.5 | 1.7725 / 49.6 | element 6 |
| 11 | 13.65 | 1.5 | air |  |
| 12 | 18.165 | 14.64 | 1.48749 / 70.1 | element 7 |
| 13 | -19.156 | 3 | air |  |
| 14 | -18.533 | 2.5 | 1.62041 / 60.3 | element 8 |
| 15 | 15.852 | 3 | 1.72151 / 29.2 | element 9 |
| 16 | -303.071 | 1 | air |  |
| 17 | -33.465 | 1 | 1.92286 / 20.9 | element 10 |
| 18 | 29.201 | 7 | 1.48749 / 70.1 | element 11 |
| 19 | -15.924 | 0.1 | air |  |
| 20 | 82.105 | 5.8 | 1.7725 / 49.6 | element 12 |
| 21 | -35.13 | 36.497 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.5235E-06 | -9.7912E-10 | 2.0882E-13 | 2.6494E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.3 | mm | 0.0572 | printed | Example 1 in text.md |
| bf | paraxial focus from the last surface |  | 36.497 | mm | 0.05 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The filter T is a flat glass plate in front of the diaphragm.
- The printed table of the shape of surface 1 (up to 44 mm from the axis) agrees with these
  coefficients to five decimals.
- Radius r6 is printed as +78.363. The aberration table of the patent (Petzval term 0.0066 of
  surface 6) needs a negative radius. With -78.363 the focal length is 14.30 and the image distance
  36.50, as printed.
- Stop: the text says that the diaphragm is between the fifth and the sixth member.
- The table was read by an AI from the text of the patent and traced before it was taken.
