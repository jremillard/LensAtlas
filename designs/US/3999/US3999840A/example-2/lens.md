# Camera lens, 13 elements, 14.3 mm, f/2.8

- lens: US3999840A/example-2
- source: US3999840A
- example: Example 2 in text.md
- type: camera lens
- elements: 13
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
surface". It has 13 elements and 1 aspheric surface. The focal length is 14.3 mm at f/2.8, with a
half field of 57.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.5 behind surface 14, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 141.395 | 5 | 1.60311 / 60.7 | element 1, asphere |
| 2 | 31.477 | 22.77 | air |  |
| 3 | 61.359 | 6 | 1.72151 / 29.2 | element 2 |
| 4 | 936.733 | 2.5 | 1.7725 / 49.6 | element 3 |
| 5 | 27.667 | 8.466 | air |  |
| 6 | 80.973 | 5 | 1.80518 / 25.4 | element 4 |
| 7 | -88.739 | 5.958 | 1.64328 / 47.9 | element 5 |
| 8 | infinity | 1.5 | air |  |
| 9 | infinity | 1.8 | 1.51633 / 64.1 | element 6 |
| 10 | infinity | 0.5 | air |  |
| 11 | 20.662 | 1 | 1.7725 / 49.6 | element 7 |
| 12 | 9.627 | 3 | air |  |
| 13 | 16.95 | 13.432 | 1.48749 / 70.1 | element 8 |
| 14 | -14.296 | 3 | air |  |
| 15 | -28.095 | 2.87 | 1.62041 / 60.3 | element 9 |
| 16 | 21.179 | 2.5 | 1.72151 / 29.2 | element 10 |
| 17 | 89.099 | 1 | air |  |
| 18 | -36.119 | 1 | 1.84666 / 23.9 | element 11 |
| 19 | 28.905 | 7 | 1.48749 / 70.1 | element 12 |
| 20 | -16.098 | 0.1 | air |  |
| 21 | 66.585 | 5.8 | 1.7725 / 49.6 | element 13 |
| 22 | -41.712 | 36.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.5263E-06 | -7.4595E-10 | 2.6068E-13 | -1.5147E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.3 | mm | 0.0572 | printed | Example 2 in text.md |
| bf | paraxial focus from the last surface |  | 36.5 | mm | 0.05 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The filter T is a flat glass plate in front of the diaphragm.
- The printed table of the shape of surface 1 (up to 44 mm from the axis) agrees with these
  coefficients to five decimals.
- The image distance is printed as 3.6500, a shifted decimal point. Used: 36.500.
- Stop: the text says that the diaphragm is between the fifth and the sixth member.
- The table was read by an AI from the text of the patent and traced before it was taken.
