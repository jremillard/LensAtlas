# Projection lens, 4 elements, 9.356 mm

- lens: US8363327B2/example-1
- source: US8363327B2
- example: Example 1, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.356
- half_field_deg: 21
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Young Optics from the patent "Projection lens". It has 4 elements with 4
aspheric surfaces. The focal length is 9.356 mm, with a half field of 21 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Half field: 21 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.898908 | 3.278817 | 1.830506 / 30.74596 | asphere |
| 2 | -7.000298 | 0.1 | air | asphere |
| 3 | infinity | 0.1 | air | stop |
| 4 | 4.263075 | 3.064674 | 1.743267 / 50.89749 | asphere |
| 5 | -13.06377 | 0.19138 | air | asphere |
| 6 | -109.5523 | 1.119564 | 1.784603 / 26.51651 |  |
| 7 | 4.023385 | 6.941096 | air |  |
| 8 | 7.621422 | 3.1885 | 1.751427 / 74 |  |
| 9 | 28.76166 | 0.38813 | air |  |
| 10 | infinity | 0.4 | 1.508469 / 61.1878 | plane plate |
| 11 | infinity | 0.306 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.072164 | 6.8281E-03 | -4.1056E-04 | 5.7267E-05 | -3.1095E-06 | 1.2275E-07 |
| 2 | 0.921134 | 5.3368E-04 | 1.1657E-04 | -1.4307E-06 | -1.8543E-07 | 1.9921E-08 |
| 4 | -0.36246 | -2.6431E-03 | 1.2309E-04 | -4.7108E-06 | -3.5078E-07 | 3.6732E-08 |
| 5 | -46.0948 | -2.9246E-03 | 1.7328E-04 | 1.3165E-05 | -2.9203E-06 | 1.7089E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.356 | mm | 0.0374 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The display stands a little behind the image of a far screen: the lens is sharp for a screen at
  about 0.7 m. The patent gives no distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
