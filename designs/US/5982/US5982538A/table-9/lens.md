# Telecentric projection zoom for a stereo projector

- lens: US5982538A/table-9
- source: US5982538A
- example: Eighth Telecentric Zoom Lens, table 9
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
| 1 | 2681.6 | 3.5 | 24.7 | 3 | 49.74 | 16.822 |
| 2 | 2710.5 | 3.5 | 16 | 28.68 | 5 | 16.818 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.91041 | 17 | 1.757448 / 46.27 |  |
| 2 | 1589.30729 | 0.3 | air |  |
| 3 | 141.47938 | 17 | 1.491908 / 69.86 |  |
| 4 | -344.90091 | 4 | 1.785800 / 26.17 |  |
| 5 | 305.02501 | d5 | air |  |
| 6 | 310.0376 | 2.8 | 1.713000 / 53.90 |  |
| 7 | 38.68587 | 17.09 | air |  |
| 8 | 657.45255 | 3 | 1.537897 / 49.20 |  |
| 9 | 36.77636 | 13.8 | 1.796699 / 32.51 |  |
| 10 | 137.03021 | d10 | air |  |
| 11 | infinity | 2 | air | stop |
| 12 | 115.03073 | 10 | 1.642929 / 58.40 |  |
| 13 | -107.30142 | 23.17 | air |  |
| 14 | -47.91319 | 5 | 1.517456 / 55.52 |  |
| 15 | -75.07308 | 0.2 | air |  |
| 16 | -243.20014 | 5 | 1.717570 / 28.58 |  |
| 17 | 191.29753 | 9.7 | air |  |
| 18 | -83.7765 | 2.8 | 1.738427 / 27.60 |  |
| 19 | 116.96315 | 21 | 1.516438 / 67.40 |  |
| 20 | -79.92047 | 0.2 | air |  |
| 21 | -1192.14717 | 13 | 1.730598 / 50.48 |  |
| 22 | -111.55991 | 0.2 | air |  |
| 23 | 203.37942 | 20 | 1.734258 / 49.84 |  |
| 24 | -174.14365 | 35 | air |  |
| 25 | infinity | 71 | 1.516798 / 64.20 | plate for the prism |
| 26 | infinity | d26 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1, 546.1 nm | 86.49 | mm | 0.346 | printed | table 9 |
| f_2 | focal length | position 2, 546.1 nm | 138.39 | mm | 0.554 | printed | table 9 |
| f1_fw | focal length of lens group 1 (surfaces 1 to 5) divided by that of the whole lens in position 1 | 546.1 nm | 1.9226 |  | 0.015 | printed | table 9 |
| f2_fw | focal length of lens group 2 (surfaces 6 to 10) divided by that of the whole lens in position 1 | 546.1 nm | -0.8441 |  | 0.007 | printed | table 9 |
| f3_fw | focal length of lens group 3 (surfaces 12 to 24) divided by that of the whole lens in position 1 | 546.1 nm | 1.123 |  | 0.009 | printed | table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance and the last thickness, d26: the patent prints neither. They follow from the
  printed magnifications of 32.3 and 20.6.
- F-number: the printed one is the effective F-number on the side of the light valve at the standard
  magnification. For an object at infinity it would be about 3 % smaller.
- Field: the table prints the full angles.
- The table was read by an AI from the text of the patent and traced before it was taken.
