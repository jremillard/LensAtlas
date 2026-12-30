# Compact camera lens, 2 elements, f/10

- lens: US5327291A/table-5
- source: US5327291A
- example: Table 5
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 10
- half_field_deg: 31.0
- wavelength_um: 0.5876
- reading: AI

## Description

A short lens for simple cameras: two plastic lenses with a very wide field. The first group is a
thick, strongly curved meniscus. All lengths are for a focal length of 1 mm and can be scaled. From
the patent "Compact objective lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number. The text prefers f/10 as the largest
  aperture, and the tables print none.
- Half field: 31 degrees. The table prints 62 degrees, the full angle: the text speaks of angles up
  to 62 degrees over the full diagonal.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.1442 | 0.0627 | 1.492 / 57.2 | plastic |
| 2 | 0.1448 | 0.0295 | air | asphere |
| 3 | infinity | 0.0438 | air | stop |
| 4 | 1.1082 | 0.0151 | 1.586 / 29.9 | plastic |
| 5 | -7.201 | 0.811 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 3.23E+01 | 1.17E-01 | 1.67E-04 | 2.53E+00 |
| 5 | 0 | -1.36E-01 | -4.39E+02 | -3.27E-03 | -5.56E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 5 |
| bf | back focal length |  | 0.811 | mm | 0.0034 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aspheric equation: the text names A, B, C and D as the terms of 4th, 6th, 8th and 10th order. K is
  zero, it says.
- The table was read by an AI from the text of the patent and traced before it was taken.
