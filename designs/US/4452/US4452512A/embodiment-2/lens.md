# Zoom lens, 7 elements, 36 to 68.5 mm

- lens: US4452512A/embodiment-2
- source: US4452512A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36 to 68.5
- half_field_deg: 31 to 17.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide angle zoom lens system". It has 7
elements with spherical surfaces only. The focal length is 36 to 68.5 mm, with a half field of 31 to
17.5 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | half field (deg) | d6 | d14 |
|---|---|---|---|---|
| 1 | 36 | 31 | 36.36 | 42.26519 |
| 2 | 68.5 | 17.5 | 0.809 | 63.01316 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.6846 | 2.1 | 1.63854 / 55.4 | element 1 |
| 2 | 22.5467 | 8.424 | air |  |
| 3 | -428.99 | 2 | 1.63854 / 55.4 | element 2 |
| 4 | 49.2969 | 4.039 | air |  |
| 5 | 35.6905 | 4.3 | 1.72151 / 29.2 | element 3 |
| 6 | 75.984 | d6 | air |  |
| 7 | 36.7093 | 3.858 | 1.6516 / 58.7 | element 4 |
| 8 | -142.8056 | 0.374 | air |  |
| 9 | 23.8535 | 3.431 | 1.6516 / 58.7 | element 5 |
| 10 | 74.4075 | 3.666 | air |  |
| 11 | -158.9446 | 6.245 | 1.80518 / 25.4 | element 6 |
| 12 | 19.0457 | 4.813 | air |  |
| 13 | 79.6154 | 4.503 | 1.63636 / 35.4 | element 7 |
| 14 | -41.3063 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 68.5 | mm | 0.274 | printed | Embodiment 2 in text.md |
| f_g1 | focal length, surfaces 1 to 6 |  | -65 | mm | 0.26 | printed | lens table of Embodiment 2 in text.md |
| f_g2 | focal length, surfaces 7 to 14 |  | 41.498 | mm | 0.166 | printed | lens table of Embodiment 2 in text.md |
| f_g3 | focal length, surfaces 7 to 8 |  | 45.2 | mm | 0.1808 | printed | lens table of Embodiment 2 in text.md |
| f_g4 | focal length, surfaces 9 to 10 |  | 52.476 | mm | 0.2099 | printed | lens table of Embodiment 2 in text.md |
| f_g5 | focal length, surfaces 13 to 14 |  | 43.365 | mm | 0.1735 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
