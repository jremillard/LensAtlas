# Compact camera lens, 3 elements, f/10

- lens: US5327291A/table-2
- source: US5327291A
- example: Table 2
- type: camera lens
- elements: 3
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

A short lens for simple cameras: a glass meniscus right in front of a plastic one, and a thin
plastic lens behind the stop. The first group is a thick, strongly curved meniscus. All lengths are
for a focal length of 1 mm and can be scaled. From the patent "Compact objective lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number. The text prefers f/10 as the largest
  aperture, and the tables print none.
- Half field: 24.45 degrees. The table prints 48.9 degrees, the full angle: the text speaks of
  angles up to 62 degrees over the full diagonal.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.1363 | 0.0221 | 1.516 / 64.1 | glass |
| 2 | 0.1631 | 0.001 | air |  |
| 3 | 0.1664 | 0.0374 | 1.492 / 57.2 | plastic |
| 4 | 0.1315 | 0.0257 | air | asphere |
| 5 | infinity | 0.0381 | air | stop |
| 6 | 0.844 | 0.0203 | 1.592 / 30.8 | plastic |
| 7 | -18.19 | 0.817 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 3.54E+01 | 1.36E-01 | 7.25E-04 | 2.75E+00 |
| 7 | 0 | -4.79E-01 | -1.08E+03 | -3.49E-03 | -6.05E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 2 |
| bf | back focal length |  | 0.817 | mm | 0.0034 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aspheric equation: the text names A, B, C and D as the terms of 4th, 6th, 8th and 10th order. K is
  zero, it says.
- The table was read by an AI from the text of the patent and traced before it was taken.
