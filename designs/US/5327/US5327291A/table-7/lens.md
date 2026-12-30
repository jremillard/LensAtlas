# Compact camera lens, 3 elements, f/10

- lens: US5327291A/table-7
- source: US5327291A
- example: Table 7
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 10
- half_field_deg: 24.7
- wavelength_um: 0.5876
- reading: AI

## Description

A short lens for simple cameras: two plastic lenses, and between them a weak plate that moves for
focusing. The first group is a thick, strongly curved meniscus. All lengths are for a focal length
of 1 mm and can be scaled. From the patent "Compact objective lens".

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
- Half field: 24.7 degrees. The table prints 49.4 degrees, the full angle: the text speaks of angles
  up to 62 degrees over the full diagonal.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.1351 | 0.061 | 1.492 / 57.2 | plastic |
| 2 | 0.1297 | 0.026 | air | asphere |
| 3 | infinity | 0.0128 | air | stop |
| 4 | -266.1 | 0.0128 | 1.492 / 57.2 | plastic, asphere |
| 5 | infinity | 0.0119 | air |  |
| 6 | 0.7628 | 0.0205 | 1.586 / 29.9 | plastic |
| 7 | 10.5 | 0.813 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 3.7E+01 | 1.15E-01 | 1.67E-04 | 2.52E+00 |
| 4 | 0 | 5.32E+00 | 2.11E-01 | 1.35E-03 | 1.48E-05 |
| 7 | 0 | -6.76E-01 | -1.02E+03 | -3.26E-03 | -5.54E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 7 |
| bf | back focal length |  | 0.813 | mm | 0.0034 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aspheric equation: the text names A, B, C and D as the terms of 4th, 6th, 8th and 10th order. K is
  zero, it says.
- The table was read by an AI from the text of the patent and traced before it was taken.
