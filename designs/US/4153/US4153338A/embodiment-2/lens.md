# Zoom lens, 9 elements, 1 to 1.92547 mm

- lens: US4153338A/embodiment-2
- source: US4153338A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.92547
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide-angle zoom lens system". It has 9
elements with spherical surfaces only. The focal length is 1 to 1.92547 mm. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d6 | d17 |
|---|---|---|---|
| 1 | 1 | 1.38205 | 1.1916 |
| 2 | 1.38389 | 0.64136 | 1.42563 |
| 3 | 1.92547 | 0.0986 | 1.7558 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8793 | 0.05 | 1.6583 / 57.33 | element 1 |
| 2 | 0.6982 | 0.3611 | air |  |
| 3 | -5.1364 | 0.0556 | 1.7725 / 49.6 | element 2 |
| 4 | 1.7429 | 0.0053 | air |  |
| 5 | 1.1355 | 0.1828 | 1.66998 / 39.32 | element 3 |
| 6 | -8.5441 | d6 | air |  |
| 7 | 2.2816 | 0.0833 | 1.6515 / 58.67 | element 4 |
| 8 | -6.4978 | 0.0042 | air |  |
| 9 | 1.0444 | 0.0833 | 1.618 / 63.38 | element 5 |
| 10 | 5.5636 | 0.0042 | air |  |
| 11 | 0.7455 | 0.2083 | 1.58913 / 61.11 | element 6 |
| 12 | -1.5988 | 0.0417 | 1.5927 / 35.29 | element 7 |
| 13 | 0.7992 | 0.1389 | air |  |
| 14 | -2.2505 | 0.0417 | 1.7495 / 35.19 | element 8 |
| 15 | 0.6741 | 0.0722 | air |  |
| 16 | 2.805 | 0.0833 | 1.60342 / 38.01 | element 9 |
| 17 | -0.8461 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1.1916 | mm | 0.003 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 1.38389 | mm | 0.00554 | printed | Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1.42563 | mm | 0.003 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 1.92547 | mm | 0.0077 | printed | Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 1.7558 | mm | 0.003 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a shortest focal length of 1. The patent prints no F-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
