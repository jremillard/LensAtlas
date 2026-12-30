# Compact camera lens, 3 elements, for close objects

- lens: US5327291A/table-8
- source: US5327291A
- example: Table 8
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 10
- wavelength_um: 0.5876
- reading: AI

## Description

A short lens for simple cameras: the lens of Table 3 with an extra meniscus in front for close
objects. The first group is a thick, strongly curved meniscus. All lengths are for a focal length of
1 mm of the lens without the extra meniscus and can be scaled. From the patent "Compact objective
lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3.075 from surface 1. The patent does not say from where this distance is
  counted.
- Stop: surface 5.
- F-number 10 (focal length divided by entrance pupil diameter).
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.2856 | 0.0171 | 1.492 / 57.2 | plastic |
| 2 | 0.3313 | 0.0453 | air |  |
| 3 | 0.1351 | 0.061 | 1.492 / 57.2 | plastic |
| 4 | 0.1297 | 0.026 | air | asphere |
| 5 | infinity | 0.0384 | air | stop |
| 6 | 0.7628 | 0.0205 | 1.586 / 29.9 | plastic |
| 7 | 10.5 | 0.8855 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 3.7E+01 | 1.15E-01 | 1.67E-04 | 2.52E+00 |
| 7 | 0 | -6.76E-01 | -1.02E+03 | -3.26E-03 | -5.54E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance from the last surface | object 3.075 in front | 0.8855 | mm | 0.0075 | printed | Table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed image distance of 0.8855 is 0.7 % more than the 0.8792 of the table for an object at
  3.075.
- Aspheric equation: the text names A, B, C and D as the terms of 4th, 6th, 8th and 10th order. K is
  zero, it says.
- The table was read by an AI from the text of the patent and traced before it was taken.
