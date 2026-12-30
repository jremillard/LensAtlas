# Wide-angle projection lens with room for a mirror, 88.7 degrees

- lens: US7289270B2/embodiment-7
- source: US7289270B2
- example: Embodiment 7, tables 13 and 14 in text.md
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
- Half field: 44.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.1549 | 0.847 | 1.491 / 57.6 | element 1, asphere |
| 2 | -4.4133 | 1.0947 | air | asphere |
| 3 | -26.1233 | 0.2149 | 1.6779 / 55.3 | element 2 |
| 4 | 2.4386 | 6.2302 | air |  |
| 5 | 11.0429 | 0.7016 | 1.804 / 46.6 | element 3 |
| 6 | -11.608 | 3.1052 | air |  |
| 7 | infinity | 1.3065 | air | mask |
| 8 | infinity | 0.6211 | air | stop |
| 9 | infinity | 0.6584 | air | mask |
| 10 | 1.9109 | 0.2484 | 1.491 / 57.6 | element 4, asphere |
| 11 | 1.854 | 0.3765 | air | asphere |
| 12 | 5.5221 | 0.1074 | 1.8061 / 33.3 | element 5 |
| 13 | 1.7494 | 0.7829 | 1.48749 / 70.2 | cemented, element 6 |
| 14 | -28.504 | 0.3422 | air |  |
| 15 | 4.0854 | 1.2081 | 1.497 / 81.6 | element 7 |
| 16 | -2.8259 | 0.9564 | air |  |
| 17 | infinity | 2.9686 | 1.51633 / 64.1 |  |
| 18 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.074 | 9.6886E-02 | -4.1778E-03 | 2.5627E-03 | -1.586E-03 | -1.734E-04 | 8.6412E-05 | 6.5876E-06 | 4.5323E-06 | -1.6107E-06 | 2.4838E-07 | -1.513E-07 | 2.5948E-08 |
| 2 | -0.4224 | 8.5412E-02 | -1.3977E-03 | -1.3961E-03 | 5.1023E-03 | -2.2879E-04 | -8.4912E-04 | -1.8917E-04 | 6.5371E-06 | 5.713E-05 | 2.1605E-06 | 1.5269E-06 | -1.6619E-06 |
| 10 | 0 | 5.3583E-03 | -5.0042E-04 | -6.3243E-02 | 2.0726E-01 | -3.2285E-01 | 1.7207E-01 | 3.7605E-02 | 2.5813E-03 | -1.0744E-01 | 5.7292E-02 | 0 | 0 |
| 11 | 0 | 2.062E-03 | -2.0907E-02 | 1.7092E-01 | -4.2399E-01 | 3.9867E-01 | -4.4104E-02 | -6.7401E-02 | -1.878E-01 | 2.3043E-01 | -6.4771E-02 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1 | mm | 0.003 | printed | Embodiment 7, tables 13 and 14 in text.md |
| image | distance of the focus from the last surface | object at infinity | 0 | mm | 0.02 | printed | Embodiment 7, tables 13 and 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is printed as 1.0000 for a sphere (the K of this patent is 1 + K). The table here has the usual
  K, one less.
- Values of table 21 that follow: focal length of the first group -2.06 (calculated -2.065), of the
  first lens 9.78 without its sign (calculated -9.785).
- Beams with a pupil of 0.33 meet within 0.0016 of the focal length (rms), traced to 36 degrees from
  the axis.
- The focus for a far object lies 0.0085 in front of the last surface, because the screen is not far
  away.
- The table was read by an AI from the text of the patent and traced before it was taken.
