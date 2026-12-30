# Wide-angle projection lens with room for a mirror, 88.6 degrees

- lens: US7289270B2/embodiment-3
- source: US7289270B2
- example: Embodiment 3, tables 5 and 6 in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.0
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens for a rear projection television. The wide space behind the second lens has room for
a mirror that folds the light path. By Fujinon Corporation, from the patent "Projection lens and
projection display apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent gives all lengths for a focal length of 1. They count as mm here.

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the text. No expected value depends on it. Use an entrance pupil of 0.4 mm
  for drawings.
- Half field: 44.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.3381 | 0.6176 | 1.491 / 57.6 | element 1, asphere |
| 2 | -6.4393 | 1.3709 | air | asphere |
| 3 | -23.8106 | 0.2583 | 1.63854 / 55.4 | element 2 |
| 4 | 2.6183 | 10.6833 | air |  |
| 5 | 7.9882 | 0.2976 | 1.80518 / 25.4 | element 3 |
| 6 | -32.0648 | 0.575 | air |  |
| 7 | infinity | 1.3475 | air | mask |
| 8 | infinity | 0.4047 | air | stop |
| 9 | infinity | 1.0668 | air | mask |
| 10 | -11.5612 | 0.2583 | 1.491 / 57.6 | element 4, asphere |
| 11 | -11.6823 | 0.2206 | air | asphere |
| 12 | 17.6272 | 0.5701 | 1.51633 / 64.1 | element 5 |
| 13 | -2.0796 | 0.1123 | 1.834 / 37.2 | cemented, element 6 |
| 14 | 2.7989 | 0.8574 | 1.48749 / 70.2 | cemented, element 7 |
| 15 | -2.9115 | 0.5508 | air |  |
| 16 | 19.0041 | 0.8615 | 1.48749 / 70.2 | element 8 |
| 17 | -2.4887 | 1.735 | air |  |
| 18 | infinity | 2.0213 | 1.80518 / 25.4 |  |
| 19 | infinity | 2.4705 | 1.61272 / 58.7 | cemented |
| 20 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.7319 | 4.4217E-02 | 1.6343E-02 | -2.4219E-03 | -2.0964E-03 | 6.1676E-05 | 1.9917E-04 | 4.2156E-06 | -1.1048E-05 | -9.5314E-07 | 5.4029E-07 | -1.2984E-08 | -4.1142E-10 | -6.2779E-10 |
| 2 | -0.6596 | 4.1574E-02 | 1.7776E-02 | -1.2588E-03 | -1.661E-03 | -1.2156E-04 | 5.1895E-05 | 5.4903E-06 | 5.5479E-06 | 2.0401E-06 | -1.1125E-06 | -3.299E-09 | -3.8271E-09 | 5.5742E-09 |
| 10 | 0 | 0 | 5.8879E-02 | 0 | 1.0139E-02 | 0 | -6.0323E-03 | 0 | -6.5869E-04 | 0 | 0 | 0 | 0 | 0 |
| 11 | 0 | 0 | 7.2023E-02 | 0 | 1.3717E-02 | 0 | -2.3093E-03 | 0 | -2.1867E-03 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1 | mm | 0.003 | printed | Embodiment 3, tables 5 and 6 in text.md |
| image | distance of the focus from the last surface | object at infinity | 0 | mm | 0.02 | printed | Embodiment 3, tables 5 and 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is printed as 1.0000 for a sphere (the K of this patent is 1 + K). The table here has the usual
  K, one less.
- Values of table 21 that follow: focal length of the first group -2.62 (calculated -2.620), of the
  first lens 15.11 without its sign (calculated -15.107).
- Beams with a pupil of 0.33 meet within 0.0015 of the focal length (rms), traced to the edge of the
  field.
- The focus for a far object lies 0.0038 in front of the last surface, because the screen is not far
  away.
- The table was read by an AI from the text of the patent and traced before it was taken.
