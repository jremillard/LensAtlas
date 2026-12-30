# Telecentric projection zoom for a stereo projector

- lens: US5982538A/table-12
- source: US5982538A
- example: Eleventh Telecentric Zoom Lens, table 12
- type: zoom projection lens
- elements: 11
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
- Stop: surface 9.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | F-number | half field (deg) | d3 | d8 | d22 |
|---|---|---|---|---|---|---|
| 1 | 2691.9 | 3.5 | 24.75 | 2.95 | 46.75 | 16.953 |
| 2 | 2680.5 | 3.5 | 16.05 | 42.64 | 4.92 | 17.177 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 124.3888 | 41.1 | 1.658435 / 50.85 |  |
| 2 | -144.83943 | 3 | 1.749497 / 35.27 |  |
| 3 | 6372.42127 | d3 | air |  |
| 4 | 138.95214 | 2.87 | 1.700301 / 47.84 |  |
| 5 | 36.53094 | 15.95 | air |  |
| 6 | 223.22345 | 2.2 | 1.487489 / 70.44 |  |
| 7 | 32.98654 | 6.57 | 1.749497 / 35.27 |  |
| 8 | 96.17392 | d8 | air |  |
| 9 | infinity | 1.96 | air | stop |
| 10 | 56.45022 | 8.81 | 1.516798 / 64.20 |  |
| 11 | -108.68959 | 16.45 | air |  |
| 12 | -34.70872 | 4.89 | 1.516798 / 64.20 |  |
| 13 | -43.98318 | 0.1 | air |  |
| 14 | -244.33464 | 4.89 | 1.755198 / 27.53 |  |
| 15 | 68.00656 | 16.58 | air |  |
| 16 | -307.30774 | 2.2 | 1.698944 / 30.05 |  |
| 17 | 68.83636 | 33.27 | 1.638542 / 55.45 |  |
| 18 | -86.25807 | 0.1 | air |  |
| 19 | 166.875 | 29.36 | 1.696999 / 48.51 |  |
| 20 | -131.84891 | 34.18 | air |  |
| 21 | infinity | 71 | 1.516798 / 64.20 | plate for the prism |
| 22 | infinity | d22 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1, 546.1 nm | 86.49 | mm | 0.346 | printed | table 12 |
| f_2 | focal length | position 2, 546.1 nm | 138.34 | mm | 0.553 | printed | table 12 |
| f1_fw | focal length of lens group 1 (surfaces 1 to 3) divided by that of the whole lens in position 1 | 546.1 nm | 2.482 |  | 0.02 | printed | table 12 |
| f2_fw | focal length of lens group 2 (surfaces 4 to 8) divided by that of the whole lens in position 1 | 546.1 nm | -1.0352 |  | 0.008 | printed | table 12 |
| f3_fw | focal length of lens group 3 (surfaces 10 to 20) divided by that of the whole lens in position 1 | 546.1 nm | 1.1452 |  | 0.009 | printed | table 12 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance and the last thickness, d22: the patent prints neither. They follow from the
  printed magnifications of 32.3 and 20.5.
- F-number: the printed one is the effective F-number on the side of the light valve at the standard
  magnification. For an object at infinity it would be about 3 % smaller.
- Field: the table prints the full angles.
- The table was read by an AI from the text of the patent and traced before it was taken.
