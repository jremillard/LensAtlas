# Telecentric projection zoom for a stereo projector

- lens: US5982538A/table-10
- source: US5982538A
- example: Ninth Telecentric Zoom Lens, table 10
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
| 1 | 2699.5 | 3.5 | 24.7 | 3 | 46.97 | 16.821 |
| 2 | 2700 | 3.5 | 16.05 | 43.07 | 5 | 16.946 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 129.89548 | 22 | 1.716997 / 47.96 |  |
| 2 | -787.67881 | 2.14 | air |  |
| 3 | -480.53082 | 7 | 1.516798 / 64.20 |  |
| 4 | -255.30804 | 4 | 1.755198 / 27.53 |  |
| 5 | -4334.86218 | d5 | air |  |
| 6 | 130.46471 | 2.2 | 1.744001 / 44.72 |  |
| 7 | 37.85032 | 16.89 | air |  |
| 8 | 713.08743 | 3 | 1.487489 / 70.44 |  |
| 9 | 36.03515 | 12.02 | 1.749497 / 35.27 |  |
| 10 | 132.91566 | d10 | air |  |
| 11 | infinity | 1.96 | air | stop |
| 12 | 58.54179 | 8.81 | 1.516798 / 64.20 |  |
| 13 | -100.1623 | 16.39 | air |  |
| 14 | -38.59435 | 4.89 | 1.516798 / 64.20 |  |
| 15 | -53.95439 | 0.2 | air |  |
| 16 | -236.64161 | 4.89 | 1.755198 / 27.53 |  |
| 17 | 70.36245 | 18.81 | air |  |
| 18 | -266.05833 | 2 | 1.698944 / 30.05 |  |
| 19 | 75.25389 | 33.27 | 1.638542 / 55.45 |  |
| 20 | -84.97013 | 0.2 | air |  |
| 21 | 171.74823 | 29.36 | 1.696999 / 48.51 |  |
| 22 | -138.59026 | 40.38 | air |  |
| 23 | infinity | 71 | 1.516798 / 64.20 | plate for the prism |
| 24 | infinity | d24 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1, 546.1 nm | 86.5 | mm | 0.346 | printed | table 10 |
| f_2 | focal length | position 2, 546.1 nm | 138.4 | mm | 0.554 | printed | table 10 |
| f1_fw | focal length of lens group 1 (surfaces 1 to 5) divided by that of the whole lens in position 1 | 546.1 nm | 2.4513 |  | 0.02 | printed | table 10 |
| f2_fw | focal length of lens group 2 (surfaces 6 to 10) divided by that of the whole lens in position 1 | 546.1 nm | -1.0438 |  | 0.008 | printed | table 10 |
| f3_fw | focal length of lens group 3 (surfaces 12 to 22) divided by that of the whole lens in position 1 | 546.1 nm | 1.1915 |  | 0.01 | printed | table 10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 7: the table prints "37.85.032"; 37.85032 is used, and the focal lengths then fit.
- Object distance and the last thickness, d24: the patent prints neither. They follow from the
  printed magnifications of 32.3 and 20.6.
- F-number: the printed one is the effective F-number on the side of the light valve at the standard
  magnification. For an object at infinity it would be about 3 % smaller.
- Field: the table prints the full angles.
- The table was read by an AI from the text of the patent and traced before it was taken.
