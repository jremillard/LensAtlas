# Zoom lens, 9 elements, 1 to 1.8889 mm

- lens: US4153338A/embodiment-1
- source: US4153338A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.8889
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide-angle zoom lens system". It has 9
elements with spherical surfaces only. The focal length is 1 to 1.8889 mm. The table gives 3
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
| 1 | 1 | 1.29136 | 1.1939 |
| 2 | 1.3744 | 0.58547 | 1.4291 |
| 3 | 1.8889 | 0.07186 | 1.7523 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7377 | 0.0486 | 1.6968 / 64.15 | element 1 |
| 2 | 0.679 | 0.3506 | air |  |
| 3 | -2.7157 | 0.0539 | 1.757 / 55.52 | element 2 |
| 4 | 2.0895 | 0.0053 | air |  |
| 5 | 1.2351 | 0.1775 | 1.66998 / 47.87 | element 3 |
| 6 | -3.8272 | d6 | air |  |
| 7 | 2.2116 | 0.0833 | 1.618 / 39.32 | element 4 |
| 8 | -6.1865 | 0.0042 | air |  |
| 9 | 1.0978 | 0.0833 | 1.618 / 63.38 | element 5 |
| 10 | 6.0994 | 0.0833 | air |  |
| 11 | 0.7667 | 0.2083 | 1.618 / 63.38 | element 6 |
| 12 | -1.5956 | 0.0417 | 1.62588 / 35.7 | element 7 |
| 13 | 0.8222 | 0.1111 | air |  |
| 14 | -2.1127 | 0.0417 | 1.7495 / 35.19 | element 8 |
| 15 | 0.6815 | 0.0722 | air |  |
| 16 | 2.0557 | 0.0833 | 1.60342 / 38.01 | element 9 |
| 17 | -0.8465 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1.1939 | mm | 0.003 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 1.3744 | mm | 0.0055 | printed | Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1.4291 | mm | 0.003 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 1.8889 | mm | 0.00756 | printed | Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 1.7523 | mm | 0.003 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a shortest focal length of 1. The patent prints no F-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
