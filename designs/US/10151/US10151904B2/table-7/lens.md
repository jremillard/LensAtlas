# Wide-angle lens, 9 elements

- lens: US10151904B2/table-7
- source: US10151904B2
- example: Table 7, in text.md
- type: fisheye lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 92.5
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Young Optics from the patent "Optical imaging device". It has 9 elements with 8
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
- Half field: 92.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.94 | 1.2 | 1.834 / 42.713 |  |
| 2 | 7.4045 | 2.5524 | air |  |
| 3 | 44.65025 | 0.7318 | 1.546 / 56.08 | asphere |
| 4 | 4.305539 | 2.5588 | air | asphere |
| 5 | -40.7704 | 0.7409 | 1.546 / 56.08 | asphere |
| 6 | 2.878619 | 1.081 | air | asphere |
| 7 | 9.7811 | 1.8376 | 1.946 / 17.984 |  |
| 8 | -9.781 | 0.5841 | air |  |
| 9 | -2.58759 | 0.7886 | 1.546 / 56.08 | asphere |
| 10 | -4.13493 | 0.2565 | air | asphere |
| 11 | infinity | 0.4145 | air | stop |
| 12 | 8.1726 | 1.7115 | 1.497 / 81.608 |  |
| 13 | -4.007 | 0.216 | air |  |
| 14 | -14.63 | 0.5003 | 1.923 / 20.884 |  |
| 15 | 5.3239 | 2.0311 | 1.497 / 81.608 |  |
| 16 | -7.559 | 0.2 | air |  |
| 17 | 6.743735 | 2.4017 | 1.546 / 56.08 | asphere |
| 18 | -5.29752 | 2.993 | air | asphere |
| 19 | infinity | 0.8 | 1.517 / 64.167 | plane plate |
| 20 | infinity | 0.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 6.5E-04 | 5.73E-05 | -5.3E-06 | 2.53E-07 | -6.3E-09 | 6.48E-11 |
| 4 | 0 | 1.313E-03 | 3.15E-04 | -6.8E-05 | 5.46E-06 | -1.6E-07 | 2.16E-09 |
| 5 | 0 | 1.1376E-02 | -6.4E-03 | 1.466E-03 | -1.8E-04 | 1.2E-05 | -3.3E-07 |
| 6 | 0 | 8.494E-03 | -9.11E-03 | 2.485E-03 | -3.3E-04 | 2.18E-05 | -1.2E-06 |
| 9 | 0 | 2.4729E-02 | 1.947E-03 | -1.3E-03 | 5.05E-04 | -1.2E-04 | 0 |
| 10 | 0 | 1.9552E-02 | 1.19E-03 | 8.3E-04 | -7.2E-04 | 0 | 0 |
| 17 | 0 | -4.7E-04 | 2.85E-04 | -2.6E-05 | 9.51E-07 | -2.2E-08 | -4.5E-10 |
| 18 | 0 | 3.448E-03 | -9.4E-06 | 4.87E-05 | -7.3E-06 | 3.88E-07 | -8.3E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ih_1 | image height of the chief ray, magnitude | 10 deg | 0.2657 | mm | 0.00159 | printed | Table 12 in text.md |
| ih_2 | image height of the chief ray, magnitude | 50 deg | 1.35 | mm | 0.0081 | printed | Table 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
