# Wide-angle projection lens with room for a mirror, 82.6 degrees

- lens: US7289270B2/embodiment-8
- source: US7289270B2
- example: Embodiment 8, tables 15 and 16 in text.md
- type: projection lens
- elements: 7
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
- Half field: 41.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.7739 | 0.6104 | 1.491 / 57.6 | element 1, asphere |
| 2 | 3.3759 | 1.7201 | air | asphere |
| 3 | -13.8388 | 0.1554 | 1.62041 / 60.3 | element 2 |
| 4 | 1.8475 | 4.1127 | air |  |
| 5 | 6.5722 | 0.5732 | 1.7432 / 49.3 | element 3 |
| 6 | -8.2096 | 1.8311 | air |  |
| 7 | infinity | 0.948 | air | mask |
| 8 | infinity | 0.4217 | air | stop |
| 9 | infinity | 0.6765 | air | mask |
| 10 | 1.4413 | 0.2775 | 1.491 / 57.6 | element 4, asphere |
| 11 | 1.5308 | 0.5234 | air | asphere |
| 12 | 39.6744 | 0.0999 | 1.8061 / 33.3 | element 5 |
| 13 | 1.4611 | 0.7807 | 1.58913 / 61.2 | cemented, element 6 |
| 14 | -10.738 | 0.0555 | air |  |
| 15 | 3.4209 | 1.0082 | 1.51633 / 64.1 | element 7 |
| 16 | -2.4087 | 0.8124 | air |  |
| 17 | infinity | 2.3194 | 1.51633 / 64.1 |  |
| 18 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.074 | 3.439E-02 | 8.4644E-03 | -1.3923E-03 | -3.0186E-03 | 4.5837E-04 | 3.8366E-04 | -8.3457E-06 | -3.5247E-05 | -3.3E-06 | 2.657E-06 | -5.1782E-08 | -1.8413E-09 | -3.153E-09 |
| 2 | -0.4224 | 4.7686E-02 | 6.3149E-03 | -1.8709E-03 | -2.0364E-03 | -4.5283E-05 | 1.7039E-04 | 2.0729E-05 | 1.556E-05 | 6.2209E-06 | -9.5622E-06 | -1.3157E-08 | -1.7128E-08 | 2.7996E-08 |
| 10 | 0 | 0 | 8.8685E-02 | -2.0505E-01 | 3.4835E-01 | -2.7262E-01 | 2.452E-02 | 2.5554E-02 | -5.7864E-03 | 3.695E-03 | 3.3163E-03 | 0 | 0 | 0 |
| 11 | 0 | 0 | 9.2105E-02 | 5.5769E-02 | -2.9197E-01 | 4.2901E-01 | -1.6764E-01 | -1.4366E-01 | -6.9608E-03 | 8.2864E-02 | 1.3655E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1 | mm | 0.003 | printed | Embodiment 8, tables 15 and 16 in text.md |
| image | distance of the focus from the last surface | object at infinity | 0 | mm | 0.02 | printed | Embodiment 8, tables 15 and 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is printed as 1.0000 for a sphere (the K of this patent is 1 + K). The table here has the usual
  K, one less.
- Values of table 21 that follow: focal length of the first group -1.73 (calculated -1.726), of the
  first lens 8.39 without its sign (calculated -8.394).
- Beams with a pupil of 0.33 meet within 0.0015 of the focal length (rms), traced to the edge of the
  field.
- The focus for a far object lies 0.0071 in front of the last surface, because the screen is not far
  away.
- The table was read by an AI from the text of the patent and traced before it was taken.
