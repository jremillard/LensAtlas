# Wide-angle lens, 7 elements

- lens: US10151904B2/table-1
- source: US10151904B2
- example: Table 1, in text.md
- type: fisheye lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 93
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Young Optics from the patent "Optical imaging device". It has 7 elements with 6
aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 93 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.1 | 1 | 1.804 / 46.5 |  |
| 2 | 7.8 | 4.6 | air |  |
| 3 | -8.86881 | 1.5 | 1.53 / 55.7 | asphere |
| 4 | 3.320188 | 3.2 | air | asphere |
| 5 | -13.9231 | 3.3 | 1.53 / 55.7 | asphere |
| 6 | 3.373347 | 0.1 | air | asphere |
| 7 | 3.173317 | 3.8 | 1.635 / 23.9 | asphere |
| 8 | -13.6781 | 1.8 | air | asphere |
| 9 | infinity | 0.1 | air | stop |
| 10 | 62.4 | 0.9 | 1.922 / 20.8 |  |
| 11 | 3.5 | 1.7 | 1.487 / 70.4 |  |
| 12 | -3.5 | 0.1 | air |  |
| 13 | 7.4 | 1.8 | 1.497 / 81.6 |  |
| 14 | -4.8 | 3.9 | air |  |
| 15 | infinity | 0.8 | 1.516 / 64.1 | plane plate |
| 16 | infinity | 0.3 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -43.9092 | 1.235E-03 | -1.98E-05 | 1.3E-07 | 4.04E-10 |
| 4 | -0.46973 | 3.01E-04 | -3.2E-04 | 6.76E-05 | -3.36E-06 |
| 5 | 13.38385 | -7.35E-03 | 9.8E-04 | -7.57E-05 | 2.86E-06 |
| 6 | -0.48154 | 2.0112E-02 | -4.95E-03 | 4.66E-04 | -1.5E-05 |
| 7 | -1.23308 | 2.1523E-02 | -4.28E-03 | 4.63E-04 | -1.64E-05 |
| 8 | -2.93192 | 7.241E-03 | 3.74E-04 | 1.86E-05 | 5.51E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ih_1 | image height of the chief ray, magnitude | 15 deg | 0.2785 | mm | 0.00167 | printed | Table 9 in text.md |
| ih_2 | image height of the chief ray, magnitude | 50 deg | 0.9994 | mm | 0.006 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
