# Telecentric projection zoom for a stereo projector

- lens: US5982538A/table-4
- source: US5982538A
- example: Third Telecentric Zoom Lens, table 4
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
| 1 | 2700.2 | 3.5 | 24.7 | 3 | 47.57 | 16.853 |
| 2 | 2701.4 | 3.5 | 16 | 42.86 | 7.69 | 16.88 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.29455 | 3 | 1.784715 / 25.70 |  |
| 2 | 88.35353 | 25.48 | 1.516798 / 64.20 |  |
| 3 | 632.70478 | 0.3 | air |  |
| 4 | 160.4916 | 9.95 | 1.719998 / 50.34 |  |
| 5 | 429.33397 | d5 | air |  |
| 6 | 206.68261 | 3 | 1.743299 / 49.22 |  |
| 7 | 41.9806 | 20.29 | air |  |
| 8 | 274.21895 | 3 | 1.518233 / 58.96 |  |
| 9 | 39.60209 | 12 | 1.806099 / 33.27 |  |
| 10 | 114.44343 | d10 | air |  |
| 11 | infinity | 2 | air | stop |
| 12 | 48.51684 | 10 | 1.743299 / 49.22 |  |
| 13 | 65.60146 | 2 | air |  |
| 14 | 158.42928 | 8 | 1.696802 / 55.46 |  |
| 15 | -301.01477 | 34.82 | air |  |
| 16 | -31.7344 | 3 | 1.784715 / 25.70 |  |
| 17 | 130.13888 | 21.99 | 1.516798 / 64.20 |  |
| 18 | -53.05117 | 0.3 | air |  |
| 19 | -213.11755 | 11 | 1.712999 / 53.94 |  |
| 20 | -86.36616 | 0.3 | air |  |
| 21 | 183.03856 | 19 | 1.806104 / 40.73 |  |
| 22 | -189.92627 | 30.51 | air |  |
| 23 | infinity | 71 | 1.516798 / 64.20 | plate for the prism |
| 24 | infinity | d24 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1, 546.1 nm | 86.5 | mm | 0.346 | printed | table 4 |
| f_2 | focal length | position 2, 546.1 nm | 138.4 | mm | 0.554 | printed | table 4 |
| f1_fw | focal length of lens group 1 (surfaces 1 to 5) divided by that of the whole lens in position 1 | 546.1 nm | 2.3741 |  | 0.019 | printed | table 4 |
| f2_fw | focal length of lens group 2 (surfaces 6 to 10) divided by that of the whole lens in position 1 | 546.1 nm | -1.0151 |  | 0.008 | printed | table 4 |
| f3_fw | focal length of lens group 3 (surfaces 12 to 22) divided by that of the whole lens in position 1 | 546.1 nm | 1.2274 |  | 0.01 | printed | table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance and the last thickness, d24: the patent prints neither. They follow from the
  printed magnifications of 32.3 and 20.6.
- F-number: the printed one is the effective F-number on the side of the light valve at the standard
  magnification. For an object at infinity it would be about 3 % smaller.
- Field: the table prints the full angles.
- The table was read by an AI from the text of the patent and traced before it was taken.
