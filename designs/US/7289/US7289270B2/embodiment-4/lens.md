# Wide-angle projection lens with room for a mirror, 88.7 degrees

- lens: US7289270B2/embodiment-4
- source: US7289270B2
- example: Embodiment 4, tables 7 and 8 in text.md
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
| 1 | -3.0927 | 0.6176 | 1.491 / 57.6 | element 1, asphere |
| 2 | -5.4464 | 1.2476 | air | asphere |
| 3 | -20.9547 | 0.247 | 1.63854 / 55.4 | element 2 |
| 4 | 2.8056 | 9.6616 | air |  |
| 5 | 12.2003 | 0.5709 | 1.7552 / 27.5 | element 3 |
| 6 | -14.8426 | 2.5393 | air |  |
| 7 | infinity | 0.8309 | air | mask |
| 8 | infinity | 0.281 | air | stop |
| 9 | infinity | 0.8421 | air | mask |
| 10 | -3.1135 | 0.2583 | 1.491 / 57.6 | element 4, asphere |
| 11 | -2.9812 | 0.703 | air | asphere |
| 12 | -6.1939 | 0.1123 | 1.834 / 37.2 | element 5 |
| 13 | 2.1486 | 0.7748 | 1.48749 / 70.2 | cemented, element 6 |
| 14 | -2.962 | 0.2503 | air |  |
| 15 | 7.1937 | 1.0167 | 1.48749 / 70.2 | element 7 |
| 16 | -2.3176 | 1.7348 | air |  |
| 17 | infinity | 2.0211 | 1.80518 / 25.4 |  |
| 18 | infinity | 2.4702 | 1.61272 / 58.7 | cemented |
| 19 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.7926 | 4.3683E-02 | 1.6018E-02 | -2.2504E-03 | -2.1589E-03 | 5.0027E-05 | 2.0005E-04 | 5.2065E-06 | -1.0894E-05 | -9.8254E-07 | 5.3285E-07 | -1.3001E-08 | -4.1201E-10 | -6.2875E-10 |
| 2 | -0.8258 | 3.7823E-02 | 2.0299E-02 | -1.8558E-03 | -1.7396E-03 | -1.2068E-04 | 5.6398E-05 | 7.1433E-06 | 6.0355E-06 | 2.0806E-06 | -1.1649E-06 | -3.3034E-09 | -3.8326E-09 | 5.5828E-09 |
| 10 | 0 | 0 | 2.2242E-02 | 0 | -1.0243E-02 | 0 | 2.1165E-02 | 0 | -2.3371E-02 | 0 | 0 | 0 | 0 | 0 |
| 11 | 0 | 0 | 3.8495E-02 | 0 | -1.928E-03 | 0 | 1.1803E-02 | 0 | -1.5257E-02 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1 | mm | 0.003 | printed | Embodiment 4, tables 7 and 8 in text.md |
| image | distance of the focus from the last surface | object at infinity | 0 | mm | 0.02 | printed | Embodiment 4, tables 7 and 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is printed as 1.0000 for a sphere (the K of this patent is 1 + K). The table here has the usual
  K, one less.
- Values of table 21 that follow: focal length of the first group -2.77 (calculated -2.768), of the
  first lens 15.95 without its sign (calculated -15.954).
- Beams with a pupil of 0.33 meet within 0.0015 of the focal length (rms), traced to the edge of the
  field.
- The focus for a far object lies 0.0035 in front of the last surface, because the screen is not far
  away.
- The table was read by an AI from the text of the patent and traced before it was taken.
