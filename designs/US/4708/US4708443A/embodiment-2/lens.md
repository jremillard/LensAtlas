# Zoom lens, 15 elements, 36 to 130 mm

- lens: US4708443A/embodiment-2
- source: US4708443A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 130
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 15 elements with
spherical surfaces only. The focal length is 36 to 130 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d14 | d20 | d28 |
|---|---|---|---|---|---|
| 1 | 36 | 1.5 | 20.19 | 10.56 | 47.22287 |
| 2 | 85 | 17.26 | 7.36 | 4.91 | 65.63027 |
| 3 | 130 | 23.51 | 0.8 | 3.92 | 73.2032 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 154.8968 | 2.3 | 1.80518 / 25.43 | element 1 |
| 2 | 45.3135 | 7.1001 | 1.54771 / 62.83 | element 2 |
| 3 | -381.2565 | 0.1 | air |  |
| 4 | 46.6902 | 4.5998 | 1.788 / 47.38 | element 3 |
| 5 | 363.8236 | d5 | air |  |
| 6 | -693.0691 | 1.1 | 1.72916 / 54.68 | element 4 |
| 7 | 18.0061 | 4.7005 | air |  |
| 8 | -330.8092 | 1.1 | 1.7725 / 49.66 | element 5 |
| 9 | 25.9091 | 3.39 | 1.80518 / 25.43 | element 6 |
| 10 | 574.5947 | 1.5302 | air |  |
| 11 | -43.2765 | 1 | 1.72916 / 54.68 | element 7 |
| 12 | 185.5786 | 0.1 | air |  |
| 13 | 36.8904 | 1.89 | 1.84666 / 23.78 | element 8 |
| 14 | 70.9466 | d14 | air |  |
| 15 | 38.3037 | 4.3 | 1.55963 / 61.17 | element 9 |
| 16 | -42.3613 | 0.1 | air |  |
| 17 | 41.0704 | 3.0405 | 1.53172 / 48.9 | element 10 |
| 18 | -487.5034 | 2.1065 | air |  |
| 19 | -36.8331 | 1.4188 | 1.80518 / 25.43 | element 11 |
| 20 | 482.0025 | d20 | air |  |
| 21 | 36.8102 | 8.336 | 1.55963 / 61.17 | element 12 |
| 22 | -36.2265 | 5.0639 | air |  |
| 23 | -24.6299 | 1 | 1.8044 / 39.58 | element 13 |
| 24 | 41.1204 | 2.4 | air |  |
| 25 | -208.0241 | 3.2891 | 1.57501 / 41.49 | element 14 |
| 26 | -29.3027 | 0.1 | air |  |
| 27 | 71.3475 | 3.4825 | 1.51633 / 64.15 | element 15 |
| 28 | -74.518 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 85 | mm | 0.34 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 130 | mm | 0.52 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The shortest focal length is 36.22 mm by calculation, printed as 36. The printed ratios of the
  group focal lengths to it (1.76 and -0.475) belong to 36.22 too.
- The table was read by an AI from the text of the patent and traced before it was taken.
