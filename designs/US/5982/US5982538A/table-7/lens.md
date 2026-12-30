# Telecentric projection zoom for a stereo projector

- lens: US5982538A/table-7
- source: US5982538A
- example: Sixth Telecentric Zoom Lens, table 7
- type: zoom projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- f_number: 3.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a projector that sends pictures for the left and the right eye with different
polarization. The beams leave the light valve parallel to the axis, so that a polarizing switch in
front of it stays in step with its rows of pixels. Only the middle group moves to zoom; the whole
lens is then moved to focus. The table runs from the screen to the light valve.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | F-number | half field (deg) | d5 | d10 | d26 |
|---|---|---|---|---|---|---|
| 1 | 2681.8 | 3.5 | 24.65 | 3 | 50.13 | 16.843 |
| 2 | 2672.8 | 3.5 | 16 | 27.57 | 5 | 16.911 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.6853 | 17 | 1.756999 / 47.71 |  |
| 2 | 1502.29532 | 0.3 | air |  |
| 3 | 140.63846 | 17 | 1.487489 / 70.44 |  |
| 4 | -333.83302 | 4 | 1.784715 / 25.70 |  |
| 5 | 315.92917 | d5 | air |  |
| 6 | 312.62512 | 2.8 | 1.712999 / 53.94 |  |
| 7 | 37.53981 | 15.6 | air |  |
| 8 | 3220.46539 | 3 | 1.531720 / 48.84 |  |
| 9 | 36.69915 | 14.91 | 1.806099 / 33.27 |  |
| 10 | 151.06263 | d10 | air |  |
| 11 | infinity | 2 | air | stop |
| 12 | 109.56427 | 10 | 1.638542 / 55.45 |  |
| 13 | -107.62461 | 21.99 | air |  |
| 14 | -47.44025 | 5 | 1.516798 / 64.20 |  |
| 15 | -69.52574 | 0.2 | air |  |
| 16 | -325.90555 | 5 | 1.717359 / 29.50 |  |
| 17 | 171.04783 | 10.87 | air |  |
| 18 | -74.88566 | 2.8 | 1.728251 / 28.32 |  |
| 19 | 110.84506 | 21 | 1.516798 / 64.20 |  |
| 20 | -75.24197 | 0.2 | air |  |
| 21 | -1146.60466 | 13 | 1.719998 / 50.34 |  |
| 22 | -115.01993 | 0.2 | air |  |
| 23 | 184.01021 | 20 | 1.712999 / 53.94 |  |
| 24 | -177.82602 | 33.39 | air |  |
| 25 | infinity | 71 | 1.516798 / 64.20 | plate for the prism |
| 26 | infinity | d26 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1, 546.1 nm | 86.5 | mm | 0.346 | printed | table 7 |
| f_2 | focal length | position 2, 546.1 nm | 138.4 | mm | 0.554 | printed | table 7 |
| f1_fw | focal length of lens group 1 (surfaces 1 to 5) divided by that of the whole lens in position 1 | 546.1 nm | 1.8701 |  | 0.015 | printed | table 7 |
| f2_fw | focal length of lens group 2 (surfaces 6 to 10) divided by that of the whole lens in position 1 | 546.1 nm | -0.8267 |  | 0.007 | printed | table 7 |
| f3_fw | focal length of lens group 3 (surfaces 12 to 24) divided by that of the whole lens in position 1 | 546.1 nm | 1.1194 |  | 0.009 | printed | table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance and the last thickness, d26: the patent prints neither. They follow from the
  printed magnifications of 32.3 and 20.3.
- F-number: the printed one is the effective F-number on the side of the light valve at the standard
  magnification. For an object at infinity it would be about 3 % smaller.
- Field: the table prints the full angles.
- The table was read by an AI from the text of the patent and traced before it was taken.
