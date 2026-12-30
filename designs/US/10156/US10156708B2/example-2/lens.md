# Projection zoom lens, 9 elements, 16.9 to 20.28 mm, f/1.6 to 1.7

- lens: US10156708B2/example-2
- source: US10156708B2
- example: Example 2, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 16.9 to 20.28
- f_number: 1.6 to 1.7
- half_field_deg: 30.01 to 25.86
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection zoom lens and projection type
image display device". It has 9 elements with 4 aspheric surfaces. The focal length is 16.9 to 20.28
mm at f/1.6 to 1.7, with a half field of 30.01 to 25.86 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/1.6 for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d16 | object distance |
|---|---|---|---|---|---|---|
| 1 | 16.9 | 1.6 | 30.01 | 9.527 | 1 | 1800 |
| 2 | not given | not given | not given | 5.02 | 5.097 | 1800 |
| 3 | 20.28 | 1.7 | 25.86 | 1.263 | 9.194 | 1800 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.577 | 2.2 | 1.53116 / 56.04 | asphere |
| 2 | 14.075 | 10 | air | asphere |
| 3 | -188.832 | 1.5 | 1.66998 / 39.27 |  |
| 4 | 24.297 | 9.635 | air |  |
| 5 | 40.873 | 3 | 1.76182 / 26.52 |  |
| 6 | 139.605 | d6 | air |  |
| 7 | 25.064 | 4.2 | 1.7859 / 44.20 |  |
| 8 | 327.769 | 10 | air |  |
| 9 | infinity | 5.284 | air | stop |
| 10 | -11.402 | 1.2 | 1.83441 / 37.28 | asphere |
| 11 | -18.611 | 1.649 | air | asphere |
| 12 | -19.682 | 1.3 | 1.74 / 28.30 |  |
| 13 | 62.256 | 5.2 | 1.59522 / 67.73 |  |
| 14 | -21.779 | 0.2 | air |  |
| 15 | 146.817 | 7 | 1.497 / 81.54 |  |
| 16 | -19.569 | d16 | air |  |
| 17 | 35.463 | 4.8 | 1.62041 / 60.29 |  |
| 18 | 984.815 | 6 | air |  |
| 19 | infinity | 25.75 | 1.5168 / 64.20 | plane plate |
| 20 | infinity | 3.35 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.4265E-05 | 2.0886E-08 | -6.0231E-11 | 0 | 0 |
| 2 | -0.434 | -1.7137E-05 | -1.8297E-08 | 5.2501E-11 | -7.2535E-13 | 0 |
| 10 | -4.9583 | 2.173E-04 | -2.8668E-06 | 1.3734E-08 | -3.718E-11 | 2.243E-13 |
| 11 | -11.3316 | 3.4203E-04 | -2.896E-06 | 1.1572E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.9 | mm | 0.22 | printed | Table 4 |
| f_3 | focal length | position 3 | 20.28 | mm | 0.264 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the distance after surface 2 as 0.000. This is a misprint for 10.000 (a digit is
  lost): with 0 the lens is blurred at all zoom positions and the focal length is 18.6 to 22.3 mm;
  with 10.000 it is sharp, the image falls at the printed 3.35 mm at all three positions and the
  focal length fits.
- The focal length is about 1 % shorter than the printed range, which is the same in all examples
  and rounded; the lens is sharp as tabulated.
- The table was read by an AI from the text of the patent and traced before it was taken.
