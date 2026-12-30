# Wide-angle lens, 8 elements

- lens: US10151904B2/table-3
- source: US10151904B2
- example: Table 3, in text.md
- type: fisheye lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 91
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Young Optics from the patent "Optical imaging device". It has 8 elements with 6
aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 91 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.6 | 1 | 1.883 / 40.7 |  |
| 2 | 6.6 | 2.9 | air |  |
| 3 | -59.7215 | 1.1 | 1.53 / 55.7 | asphere |
| 4 | 4.182236 | 3.6 | air | asphere |
| 5 | -11.717 | 0.7 | 1.53 / 55.7 | asphere |
| 6 | 3.724369 | 0.7 | air | asphere |
| 7 | 7.9 | 3.1 | 1.762 / 26.5 |  |
| 8 | -12.5 | 0.3 | air |  |
| 9 | 8.7 | 1.2 | 1.699 / 30.1 |  |
| 10 | -23 | 1.7 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | -13.6 | 0.7 | 1.923 / 20.9 |  |
| 13 | 3.2 | 1.8 | 1.743 / 49.3 |  |
| 14 | -8.5 | 0.1 | air |  |
| 15 | 5.675526 | 2.3 | 1.53 / 55.7 | asphere |
| 16 | -4.72348 | 2.5 | air | asphere |
| 17 | infinity | 0.8 | 1.516 / 64.1 | plane plate |
| 18 | infinity | 0.7 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 6.006E-03 | -2.8E-04 | 6.82E-06 | -9.32E-08 | 6.7E-10 | 0 |
| 4 | 0 | 5.932E-03 | 4.86E-04 | -7.63E-05 | 1.67E-06 | 0 | 0 |
| 5 | 0 | -3.7E-04 | -1.5E-04 | 5.55E-06 | 5.1E-08 | 0 | 0 |
| 6 | 0 | -1.75E-03 | -3.6E-04 | 3.04E-05 | -1.89E-06 | 0 | 0 |
| 15 | 0 | -2.45E-03 | 3.42E-04 | -3.86E-05 | 2.99E-06 | 0 | 0 |
| 16 | 0 | 2.497E-03 | -2.31E-05 | -1.5E-05 | 1.08E-05 | -1.56E-06 | 8.53E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ih_1 | image height of the chief ray, magnitude | 14.718 deg | 0.3531 | mm | 0.00212 | printed | Table 10 in text.md |
| ih_2 | image height of the chief ray, magnitude | 50 deg | 1.3 | mm | 0.0078 | printed | Table 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
