# Compact camera lens, 2 elements, f/10

- lens: US5327291A/table-1
- source: US5327291A
- example: Table 1
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 10
- half_field_deg: 24.45
- wavelength_um: 0.5876
- reading: AI

## Description

A short lens for simple cameras: two plastic lenses of different color spread. The first group is a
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
- Half field: 24.45 degrees. The table prints 48.9 degrees, the full angle: the text speaks of
  angles up to 62 degrees over the full diagonal.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.1369 | 0.0604 | 1.492 / 57.2 | plastic |
| 2 | 0.1314 | 0.0257 | air | asphere |
| 3 | infinity | 0.038 | air | stop |
| 4 | 0.843 | 0.0203 | 1.592 / 30.8 | plastic |
| 5 | -18.18 | 0.817 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 3.45E+01 | 1.21E-01 | 1.8E-04 | 2.77E+00 |
| 5 | 0 | -4.81E-01 | -1.08E+03 | -3.51E-03 | -6.09E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 1 |
| bf | back focal length |  | 0.817 | mm | 0.0034 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aspheric equation: the text names A, B, C and D as the terms of 4th, 6th, 8th and 10th order. K is
  zero, it says.
- The table was read by an AI from the text of the patent and traced before it was taken.
