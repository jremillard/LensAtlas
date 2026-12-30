# Zoom lens, 15 elements, 36 to 130 mm

- lens: US4708443A/embodiment-3
- source: US4708443A
- example: Embodiment 3 in text.md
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
| 1 | 36 | 1.5 | 20.51 | 10.67 | 47.81678 |
| 2 | 85 | 17.859 | 7.37 | 4.946 | 66.62762 |
| 3 | 130 | 24.61 | 0.8 | 3.9 | 74.22037 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 181.2737 | 2.31 | 1.80518 / 25.43 | element 1 |
| 2 | 45.4961 | 7.05 | 1.54771 / 62.83 | element 2 |
| 3 | -369.7884 | 0.1 | air |  |
| 4 | 47.6507 | 4.59 | 1.7859 / 44.18 | element 3 |
| 5 | 423.1766 | d5 | air |  |
| 6 | -829.0248 | 1.35 | 1.72916 / 54.68 | element 4 |
| 7 | 18.2024 | 4.4501 | air |  |
| 8 | -315.95 | 1.1 | 1.7725 / 49.66 | element 5 |
| 9 | 26.638 | 3.39 | 1.80518 / 25.43 | element 6 |
| 10 | 1025.3081 | 1.5294 | air |  |
| 11 | -44.4509 | 1 | 1.72916 / 54.68 | element 7 |
| 12 | 230.765 | 0.1 | air |  |
| 13 | 36.341 | 1.89 | 1.84666 / 23.78 | element 8 |
| 14 | 66.4838 | d14 | air |  |
| 15 | 40.074 | 4.421 | 1.58913 / 60.97 | element 9 |
| 16 | -43.6958 | 0.1 | air |  |
| 17 | 41.0508 | 3.155 | 1.53172 / 48.9 | element 10 |
| 18 | 461.777 | 2.1713 | air |  |
| 19 | -37.0252 | 1 | 1.80518 / 25.43 | element 11 |
| 20 | 496.194 | d20 | air |  |
| 21 | 37.7635 | 8.5087 | 1.58913 / 60.97 | element 12 |
| 22 | -37.7635 | 5.1047 | air |  |
| 23 | -25.396 | 1 | 1.8044 / 39.58 | element 13 |
| 24 | 41.2554 | 2.1326 | air |  |
| 25 | -242.2221 | 3.2 | 1.57501 / 41.49 | element 14 |
| 26 | -28.495 | 0.1 | air |  |
| 27 | 66.899 | 3.4825 | 1.51821 / 65.04 | element 15 |
| 28 | -95.257 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 85 | mm | 0.34 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 130 | mm | 0.52 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The shortest focal length is 36.22 mm by calculation, printed as 36. The printed ratios of the
  group focal lengths to it (1.84 and -0.495) belong to 36.22 too.
- The table was read by an AI from the text of the patent and traced before it was taken.
