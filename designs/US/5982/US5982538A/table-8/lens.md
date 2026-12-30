# Telecentric projection zoom for a stereo projector

- lens: US5982538A/table-8
- source: US5982538A
- example: Seventh Telecentric Zoom Lens, table 8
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
| 1 | 2681.7 | 3.5 | 24.55 | 3 | 50.28 | 16.842 |
| 2 | 2673 | 3.5 | 15.9 | 27.57 | 5 | 16.914 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.19748 | 17 | 1.756999 / 47.71 |  |
| 2 | 1388.20956 | 0.3 | air |  |
| 3 | 140.16029 | 17 | 1.487489 / 70.44 |  |
| 4 | -339.17276 | 4 | 1.784715 / 25.70 |  |
| 5 | 313.82829 | d5 | air |  |
| 6 | 304.77475 | 2.8 | 1.712999 / 53.94 |  |
| 7 | 37.4664 | 15.58 | air |  |
| 8 | 4784.21263 | 3 | 1.531720 / 48.84 |  |
| 9 | 36.68044 | 14.99 | 1.806099 / 33.27 |  |
| 10 | 152.41023 | d10 | air |  |
| 11 | infinity | 2 | air | stop |
| 12 | 102.60055 | 10 | 1.638542 / 55.45 |  |
| 13 | -110.43771 | 22.39 | air |  |
| 14 | -48.66046 | 5 | 1.518233 / 58.96 |  |
| 15 | -73.4017 | 0.2 | air |  |
| 16 | -259.9485 | 5 | 1.717359 / 29.50 |  |
| 17 | 199.0351 | 10.27 | air |  |
| 18 | -74.3288 | 2.8 | 1.740774 / 27.77 |  |
| 19 | 108.07447 | 21 | 1.516798 / 64.20 |  |
| 20 | -73.7776 | 0.2 | air |  |
| 21 | -1099.00216 | 13 | 1.719998 / 50.34 |  |
| 22 | -112.85365 | 0.2 | air |  |
| 23 | 172.10418 | 20 | 1.719998 / 50.34 |  |
| 24 | -193.32263 | 31.22 | air |  |
| 25 | infinity | 71 | 1.516798 / 64.20 | plate for the prism |
| 26 | infinity | d26 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1, 546.1 nm | 86.5 | mm | 0.346 | printed | table 8 |
| f_2 | focal length | position 2, 546.1 nm | 138.4 | mm | 0.554 | printed | table 8 |
| f1_fw | focal length of lens group 1 (surfaces 1 to 5) divided by that of the whole lens in position 1 | 546.1 nm | 1.8716 |  | 0.015 | printed | table 8 |
| f2_fw | focal length of lens group 2 (surfaces 6 to 10) divided by that of the whole lens in position 1 | 546.1 nm | -0.8278 |  | 0.007 | printed | table 8 |
| f3_fw | focal length of lens group 3 (surfaces 12 to 24) divided by that of the whole lens in position 1 | 546.1 nm | 1.1183 |  | 0.009 | printed | table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance and the last thickness, d26: the patent prints neither. They follow from the
  printed magnifications of 32.3 and 20.3.
- F-number: the printed one is the effective F-number on the side of the light valve at the standard
  magnification. For an object at infinity it would be about 3 % smaller.
- Field: the table prints the full angles.
- The table was read by an AI from the text of the patent and traced before it was taken.
