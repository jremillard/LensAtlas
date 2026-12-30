# Zoom lens, 11 elements, 1 to 1.587 mm

- lens: US4170402A/embodiment-2
- source: US4170402A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.587
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Very compact wide-angle zoom lens system".
It has 11 elements with spherical surfaces only. The focal length is 1 to 1.587 mm. The table gives
2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d6 | d11 | d20 |
|---|---|---|---|---|
| 1 | 1 | 1.3174 | 0.0237 | 1.510315 |
| 2 | 1.587 | 0.3328 | 0.0786 | 1.984642 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.6713 | 0.0814 | 1.72 / 42.1 | element 1 |
| 2 | 1.1523 | 0.3255 | air |  |
| 3 | -24.6163 | 0.1546 | 1.80518 / 25.4 | element 2 |
| 4 | -2.0972 | 0.0081 | air |  |
| 5 | -2.2618 | 0.061 | 1.50137 / 56.4 | element 3 |
| 6 | 2.7085 | d6 | air |  |
| 7 | 3.2343 | 0.0814 | 1.72 / 42.1 | element 4 |
| 8 | 0.7385 | 0.3836 | 1.6485 / 45.8 | element 5 |
| 9 | -1.4136 | 0.0765 | air |  |
| 10 | 1.3889 | 0.0651 | 1.72342 / 38 | element 6 |
| 11 | 0.661 | d11 | air |  |
| 12 | 0.6548 | 0.1111 | 1.804 / 46.6 | element 7 |
| 13 | 7.0504 | 0.0598 | air |  |
| 14 | -0.9411 | 0.0468 | 1.744 / 44.7 | element 8 |
| 15 | 0.8609 | 0.3999 | 1.66998 / 39.3 | element 9 |
| 16 | -0.9236 | 0.05 | air |  |
| 17 | 6.3609 | 0.0614 | 1.78472 / 25.7 | element 10 |
| 18 | 0.8373 | 0.0618 | air |  |
| 19 | -48.3564 | 0.0822 | 1.58913 / 61.1 | element 11 |
| 20 | -1.0554 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 1.587 | mm | 0.00635 | printed | Embodiment 2 in text.md |
| f_I | focal length of surfaces 1 to 6 |  | -1.7791 | mm | 0.00712 | printed | f_1 below the table, text.md |
| f_III | focal length of the last lens group, surfaces 12 to 20 |  | 1.3873 | mm | 0.00555 | printed | f_3 below the table, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives a field angle of 84 degrees at the short end, a half field of 42 degrees.
- The patent names the two faces of the air space inside the front group r_4 and r'_4. Here they are
  surfaces 4 and 5, so all later numbers are one higher than in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
