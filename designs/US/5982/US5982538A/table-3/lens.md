# Telecentric projection zoom for a stereo projector

- lens: US5982538A/table-3
- source: US5982538A
- example: Second Telecentric Zoom Lens, table 3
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
| 1 | 2700 | 3.5 | 24.7 | 3 | 51.17 | 16.881 |
| 2 | 2699.8 | 3.5 | 15.95 | 46.81 | 7.35 | 16.856 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 124.07478 | 2.8 | 1.784715 / 25.70 |  |
| 2 | 85.78888 | 26.24 | 1.516798 / 64.20 |  |
| 3 | 582.14053 | 0.3 | air |  |
| 4 | 198.86457 | 8.39 | 1.712999 / 53.94 |  |
| 5 | 515.73652 | d5 | air |  |
| 6 | 207.39088 | 2.8 | 1.743299 / 49.22 |  |
| 7 | 43.50468 | 19.11 | air |  |
| 8 | 318.52869 | 2.8 | 1.516798 / 64.20 |  |
| 9 | 40.56893 | 12 | 1.806104 / 40.73 |  |
| 10 | 129.0209 | d10 | air |  |
| 11 | infinity | 2 | air | stop |
| 12 | 44.51727 | 10 | 1.784715 / 25.70 |  |
| 13 | 47.09149 | 2 | air |  |
| 14 | 68.44778 | 8 | 1.638542 / 55.45 |  |
| 15 | 1545.82345 | 34.38 | air |  |
| 16 | -31.80698 | 2.8 | 1.784715 / 25.70 |  |
| 17 | 125.65955 | 21.62 | 1.516798 / 64.20 |  |
| 18 | -52.10327 | 0.3 | air |  |
| 19 | -230.42573 | 11 | 1.719998 / 50.34 |  |
| 20 | -83.47437 | 0.3 | air |  |
| 21 | 145.90257 | 19 | 1.785896 / 43.93 |  |
| 22 | -270.49843 | 25.08 | air |  |
| 23 | infinity | 71 | 1.516798 / 64.20 | plate for the prism |
| 24 | infinity | d24 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1, 546.1 nm | 86.5 | mm | 0.346 | printed | table 3 |
| f_2 | focal length | position 2, 546.1 nm | 138.39 | mm | 0.554 | printed | table 3 |
| f1_fw | focal length of lens group 1 (surfaces 1 to 5) divided by that of the whole lens in position 1 | 546.1 nm | 2.5681 |  | 0.021 | printed | table 3 |
| f2_fw | focal length of lens group 2 (surfaces 6 to 10) divided by that of the whole lens in position 1 | 546.1 nm | -1.1161 |  | 0.009 | printed | table 3 |
| f3_fw | focal length of lens group 3 (surfaces 12 to 22) divided by that of the whole lens in position 1 | 546.1 nm | 1.2185 |  | 0.01 | printed | table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance and the last thickness, d24: the patent prints neither. They follow from the
  printed magnifications of 32.3 and 20.6.
- F-number: the printed one is the effective F-number on the side of the light valve at the standard
  magnification. For an object at infinity it would be about 3 % smaller.
- Field: the table prints the full angles.
- The table was read by an AI from the text of the patent and traced before it was taken.
