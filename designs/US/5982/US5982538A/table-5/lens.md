# Telecentric projection zoom for a stereo projector

- lens: US5982538A/table-5
- source: US5982538A
- example: Fourth Telecentric Zoom Lens, table 5
- type: zoom projection lens
- elements: 12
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

| position | object distance | F-number | half field (deg) | d5 | d10 | d24 |
|---|---|---|---|---|---|---|
| 1 | 2701.1 | 3.5 | 24.7 | 3 | 47.55 | 19.073 |
| 2 | 2703.1 | 3.5 | 16 | 43.1 | 7.45 | 19.104 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 133.88612 | 3 | 1.784715 / 25.70 |  |
| 2 | 89.24953 | 24.07 | 1.516798 / 64.20 |  |
| 3 | 547.95995 | 0.3 | air |  |
| 4 | 161.29463 | 10.2 | 1.719998 / 50.34 |  |
| 5 | 479.64046 | d5 | air |  |
| 6 | 199.10905 | 3 | 1.743299 / 49.22 |  |
| 7 | 41.66973 | 19.91 | air |  |
| 8 | 227.60379 | 3 | 1.518233 / 58.96 |  |
| 9 | 38.57135 | 12 | 1.806099 / 33.27 |  |
| 10 | 106.17264 | d10 | air |  |
| 11 | infinity | 2 | air | stop |
| 12 | 52.23919 | 10 | 1.751322 / 47.14 |  |
| 13 | 70.41211 | 2 | air |  |
| 14 | 207.55046 | 8 | 1.701705 / 54.52 |  |
| 15 | -262.13357 | 36.22 | air |  |
| 16 | -34.45479 | 3 | 1.785000 / 25.80 |  |
| 17 | 137.43059 | 21.9 | 1.519988 / 67.08 |  |
| 18 | -54.78639 | 0.3 | air |  |
| 19 | -204.1922 | 11.29 | 1.713000 / 53.90 |  |
| 20 | -86.27577 | 0.3 | air |  |
| 21 | 176.09439 | 18.96 | 1.806000 / 40.70 |  |
| 22 | -213.46466 | 33.15 | air |  |
| 23 | infinity | 71 | 1.516798 / 64.20 | plate for the prism |
| 24 | infinity | d24 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1, 546.1 nm | 86.5 | mm | 0.346 | printed | table 5 |
| f_2 | focal length | position 2, 546.1 nm | 138.4 | mm | 0.554 | printed | table 5 |
| f1_fw | focal length of lens group 1 (surfaces 1 to 5) divided by that of the whole lens in position 1 | 546.1 nm | 2.3812 |  | 0.019 | printed | table 5 |
| f2_fw | focal length of lens group 2 (surfaces 6 to 10) divided by that of the whole lens in position 1 | 546.1 nm | -1.0204 |  | 0.008 | printed | table 5 |
| f3_fw | focal length of lens group 3 (surfaces 12 to 22) divided by that of the whole lens in position 1 | 546.1 nm | 1.226 |  | 0.01 | printed | table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance and the last thickness, d24: the patent prints neither. They follow from the
  printed magnifications of 32.3 and 20.6.
- F-number: the printed one is the effective F-number on the side of the light valve at the standard
  magnification. For an object at infinity it would be about 3 % smaller.
- Field: the table prints the full angles.
- The table was read by an AI from the text of the patent and traced before it was taken.
