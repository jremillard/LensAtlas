# Wide-angle projection lens with room for a mirror, 88.8 degrees

- lens: US7289270B2/embodiment-6
- source: US7289270B2
- example: Embodiment 6, tables 11 and 12 in text.md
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
- Half field: 44.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.167 | 0.6188 | 1.491 / 57.6 | element 1, asphere |
| 2 | -12.0767 | 1.8009 | air | asphere |
| 3 | -20.4515 | 0.2588 | 1.7859 / 44.2 | element 2 |
| 4 | 2.7509 | 7.2527 | air |  |
| 5 | 14.5745 | 0.2914 | 1.84666 / 23.8 | element 3 |
| 6 | -14.6256 | 2.9205 | air |  |
| 7 | infinity | 0.9788 | air | mask |
| 8 | infinity | 0.3049 | air | stop |
| 9 | infinity | 1.1251 | air | mask |
| 10 | -3.7539 | 0.2588 | 1.51007 / 56.2 | element 4, asphere |
| 11 | -3.3613 | 0.1398 | air | asphere |
| 12 | -26.8625 | 0.5693 | 1.51823 / 59 | element 5 |
| 13 | -1.7308 | 0.1125 | 1.79952 / 42.2 | cemented, element 6 |
| 14 | 2.3438 | 0.9314 | 1.48749 / 70.2 | cemented, element 7 |
| 15 | -3.0025 | 0.0225 | air |  |
| 16 | 6.4627 | 1.0341 | 1.48749 / 70.2 | element 8 |
| 17 | -2.4819 | 1.1172 | air |  |
| 18 | infinity | 2.7001 | 1.80518 / 25.5 |  |
| 19 | infinity | 4.0007 | 1.61272 / 58.6 | cemented |
| 20 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.0328 | 2.1299E-02 | 1.951E-02 | -1.2446E-03 | -2.221E-03 | 6.9105E-06 | 1.942E-04 | 5.7827E-06 | -1.0408E-05 | -9.0964E-07 | 5.0373E-07 | -1.2695E-08 | -4.0152E-10 | -6.1154E-10 |
| 2 | -12.1519 | 1.3757E-02 | 2.2351E-02 | -9.1357E-04 | -1.6875E-03 | -1.3116E-04 | 5.0747E-05 | 5.7035E-06 | 5.5741E-06 | 2.0172E-06 | -1.1054E-06 | -3.2257E-09 | -3.735E-09 | 5.43E-09 |
| 10 | 0 | 0 | 2.1451E-02 | 0 | 8.5464E-03 | 0 | -1.914E-02 | 0 | 1.0442E-02 | 0 | 0 | 0 | 0 | 0 |
| 11 | 0 | 0 | 2.6923E-02 | 0 | 1.4408E-02 | 0 | -2.0823E-02 | 0 | 7.7238E-03 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1 | mm | 0.003 | printed | Embodiment 6, tables 11 and 12 in text.md |
| image | distance of the focus from the last surface | object at infinity | 0 | mm | 0.02 | printed | Embodiment 6, tables 11 and 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is printed as 1.0000 for a sphere (the K of this patent is 1 + K). The table here has the usual
  K, one less.
- Values of table 21 that follow: focal length of the first group -2.16 (calculated -2.155), of the
  first lens 13.3 without its sign (calculated -13.300).
- Beams with a pupil of 0.33 meet within 0.0016 of the focal length (rms), traced to 36 degrees from
  the axis.
- The focus for a far object lies 0.0106 in front of the last surface, because the screen is not far
  away.
- The table was read by an AI from the text of the patent and traced before it was taken.
