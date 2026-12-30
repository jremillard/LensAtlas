# Wide-angle projection lens with room for a mirror, 88.7 degrees

- lens: US7289270B2/embodiment-2
- source: US7289270B2
- example: Embodiment 2, tables 3 and 4 in text.md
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
- Stop: surface 6.
- F-number: not given in the text. No expected value depends on it. Use an entrance pupil of 0.4 mm
  for drawings.
- Half field: 44.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.6124 | 0.5923 | 1.491 / 57.6 | element 1, asphere |
| 2 | -10.0362 | 1.6154 | air | asphere |
| 3 | -40.3969 | 0.2154 | 1.70565 / 35.2 | element 2 |
| 4 | 2.1799 | 5.3452 | air |  |
| 5 | infinity | 0.7853 | air | mask |
| 6 | infinity | 1.1532 | air | stop |
| 7 | infinity | 0.2154 | air | mask |
| 8 | 3.2913 | 0.6958 | 1.84666 / 23.8 | element 3 |
| 9 | -106.8393 | 1.1658 | air |  |
| 10 | -2.2285 | 0.2692 | 1.491 / 57.6 | element 4, asphere |
| 11 | -1.9291 | 0.0217 | air | asphere |
| 12 | -4.004 | 0.1077 | 1.80901 / 24.6 | element 5 |
| 13 | 2.0027 | 0.8249 | 1.48749 / 70.4 | cemented, element 6 |
| 14 | -3.1332 | 0.0215 | air |  |
| 15 | 2.8659 | 1.0048 | 1.497 / 81.6 | element 7 |
| 16 | -2.3678 | 0.1292 | 1.68167 / 31.3 | cemented, element 8 |
| 17 | -4.6633 | 0.8615 | air |  |
| 18 | infinity | 3.1513 | 1.51633 / 64.1 |  |
| 19 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.2527 | 2.8308E-02 | 1.4583E-02 | -6.4634E-04 | -1.8399E-03 | 2.4625E-05 | 1.7016E-04 | 8.5114E-07 | -9.6796E-06 | -4.251E-07 | 4.4194E-07 | -1.3006E-08 | -4.1218E-10 | -6.2903E-10 |
| 2 | -0.2536 | 2.5741E-02 | 1.2802E-02 | 1.5704E-04 | -1.3729E-03 | -9.5267E-05 | 4.9038E-05 | 2.7249E-06 | 4.4676E-06 | 1.8967E-06 | -1.0212E-06 | -3.3047E-09 | -3.8342E-09 | 5.5853E-09 |
| 10 | 0 | 0 | -3.6841E-02 | 2.5504E-02 | -2.2122E-02 | -2.764E-03 | 7.4822E-03 | 5.0979E-03 | -2.236E-03 | -1.248E-02 | 6.8003E-04 | 0 | 0 | 0 |
| 11 | 0 | 0 | -5.2522E-03 | -1.9401E-02 | 1.9781E-02 | -1.9728E-03 | -6.4098E-03 | -1.4096E-03 | 4.4291E-04 | -4.1144E-03 | -3.2142E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1 | mm | 0.003 | printed | Embodiment 2, tables 3 and 4 in text.md |
| image | distance of the focus from the last surface | object at infinity | 0 | mm | 0.02 | printed | Embodiment 2, tables 3 and 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is printed as 1.0000 for a sphere (the K of this patent is 1 + K). The table here has the usual
  K, one less.
- Values of table 21 that follow: focal length of the first group -2.25 (calculated -2.249), of the
  first lens 18.03 without its sign (calculated -18.031).
- Beams with a pupil of 0.33 meet within 0.0015 of the focal length (rms), traced to the edge of the
  field.
- The focus for a far object lies 0.0161 in front of the last surface, because the screen is not far
  away.
- The table was read by an AI from the text of the patent and traced before it was taken.
