# Wide-angle projection lens with room for a mirror, 89 degrees

- lens: US7289270B2/embodiment-5
- source: US7289270B2
- example: Embodiment 5, tables 9 and 10 in text.md
- type: projection lens
- elements: 9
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
- Half field: 44.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.9723 | 0.6777 | 1.491 / 57.6 | element 1, asphere |
| 2 | -5.2814 | 1.234 | air | asphere |
| 3 | -29.2016 | 0.2598 | 1.65844 / 50.9 | element 2 |
| 4 | 2.746 | 9.1027 | air |  |
| 5 | 16.8966 | 0.1694 | 1.834 / 37.2 | element 3 |
| 6 | 1.7975 | 0.4998 | 1.7552 / 27.5 | cemented, element 4 |
| 7 | -14.3854 | 0.9161 | air |  |
| 8 | infinity | 1.0608 | air | stop |
| 9 | infinity | 1.1859 | air | mask |
| 10 | 4.2724 | 0.2598 | 1.491 / 57.6 | element 5, asphere |
| 11 | 3.1435 | 0.3933 | air | asphere |
| 12 | 5.844 | 0.7739 | 1.48749 / 70.2 | element 6 |
| 13 | -2.1555 | 0.113 | 1.834 / 37.2 | cemented, element 7 |
| 14 | 4.534 | 0.9016 | 1.48749 / 70.2 | cemented, element 8 |
| 15 | -2.9775 | 0.0226 | air |  |
| 16 | 4.6004 | 0.9129 | 1.48749 / 70.2 | element 9 |
| 17 | -4.8918 | 1.3802 | air |  |
| 18 | infinity | 2.7107 | 1.80518 / 25.4 |  |
| 19 | infinity | 4.0164 | 1.61272 / 58.7 | cemented |
| 20 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.7782 | 3.016E-02 | 1.9561E-02 | -1.9329E-03 | -2.266E-03 | 3.3613E-05 | 1.9467E-04 | 5.543E-06 | -1.0251E-05 | -8.984E-07 | 4.8637E-07 | -1.2113E-08 | -3.8161E-10 | -5.7893E-10 |
| 2 | -3.0178 | 2.0419E-02 | 2.2878E-02 | -1.3898E-03 | -1.8062E-03 | -1.4794E-04 | 5.1414E-05 | 8.0953E-06 | 6.5633E-06 | 2.1342E-06 | -1.166E-06 | -3.0777E-09 | -3.5498E-09 | 5.1405E-09 |
| 10 | 0 | 0 | 4.7729E-02 | 0 | -7.265E-03 | 0 | 3.3356E-03 | 0 | 1.5784E-03 | 0 | -9.7929E-04 | 0 | 0 | 0 |
| 11 | 0 | 0 | 4.5265E-02 | 0 | -5.2701E-03 | 0 | 1.4584E-04 | 0 | 4.3128E-03 | 0 | -1.6263E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1 | mm | 0.003 | printed | Embodiment 5, tables 9 and 10 in text.md |
| image | distance of the focus from the last surface | object at infinity | 0 | mm | 0.02 | printed | Embodiment 5, tables 9 and 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is printed as 1.0000 for a sphere (the K of this patent is 1 + K). The table here has the usual
  K, one less.
- Values of table 21 that follow: focal length of the first group -2.69 (calculated -2.689), of the
  first lens 15.33 without its sign (calculated -15.327).
- Beams with a pupil of 0.33 meet within 0.0015 of the focal length (rms), traced to the edge of the
  field.
- The focus for a far object lies 0.0132 in front of the last surface, because the screen is not far
  away.
- The table was read by an AI from the text of the patent and traced before it was taken.
