# Telecentric projection zoom for a stereo projector

- lens: US5982538A/table-6
- source: US5982538A
- example: Fifth Telecentric Zoom Lens, table 6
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
| 1 | 2699.5 | 3.5 | 24.7 | 3 | 49.18 | 16.82 |
| 2 | 2697.5 | 3.5 | 16 | 44.72 | 7.46 | 16.822 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.23465 | 2.8 | 1.784715 / 25.70 |  |
| 2 | 81.67037 | 27.02 | 1.516798 / 64.20 |  |
| 3 | 617.52342 | 0.2 | air |  |
| 4 | 169.34983 | 7.99 | 1.719998 / 50.34 |  |
| 5 | 342.01528 | d5 | air |  |
| 6 | 213.56823 | 2.8 | 1.743299 / 49.22 |  |
| 7 | 42.62124 | 19.44 | air |  |
| 8 | 375.87834 | 2.8 | 1.518233 / 58.96 |  |
| 9 | 40.12589 | 12 | 1.777811 / 36.24 |  |
| 10 | 144.5987 | d10 | air |  |
| 11 | infinity | 2 | air | stop |
| 12 | 55.64841 | 10 | 1.803848 / 40.91 |  |
| 13 | 46.39936 | 1 | air |  |
| 14 | 55.35973 | 6 | 1.670029 / 47.25 |  |
| 15 | -285.48458 | 10.19 | air |  |
| 16 | 88.43117 | 5 | 1.620040 / 36.37 |  |
| 17 | 50.26836 | 25.8 | air |  |
| 18 | -34.76104 | 2.8 | 1.784715 / 25.70 |  |
| 19 | 439.18485 | 19.57 | 1.589128 / 61.25 |  |
| 20 | -53.0813 | 0.2 | air |  |
| 21 | -232.45781 | 13 | 1.696999 / 48.51 |  |
| 22 | -82.29081 | 0.2 | air |  |
| 23 | 177.87856 | 17 | 1.712999 / 53.94 |  |
| 24 | -211.11085 | 32.61 | air |  |
| 25 | infinity | 71 | 1.516798 / 64.20 | plate for the prism |
| 26 | infinity | d26 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1, 546.1 nm | 86.5 | mm | 0.346 | printed | table 6 |
| f_2 | focal length | position 2, 546.1 nm | 138.4 | mm | 0.554 | printed | table 6 |
| f1_fw | focal length of lens group 1 (surfaces 1 to 5) divided by that of the whole lens in position 1 | 546.1 nm | 2.4731 |  | 0.02 | printed | table 6 |
| f2_fw | focal length of lens group 2 (surfaces 6 to 10) divided by that of the whole lens in position 1 | 546.1 nm | -1.0645 |  | 0.009 | printed | table 6 |
| f3_fw | focal length of lens group 3 (surfaces 12 to 24) divided by that of the whole lens in position 1 | 546.1 nm | 1.2303 |  | 0.01 | printed | table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance and the last thickness, d26: the patent prints neither. They follow from the
  printed magnifications of 32.3 and 20.6.
- F-number: the printed one is the effective F-number on the side of the light valve at the standard
  magnification. For an object at infinity it would be about 3 % smaller.
- Field: the table prints the full angles.
- The table was read by an AI from the text of the patent and traced before it was taken.
