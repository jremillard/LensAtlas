# Zoom lens, 11 elements, 29.3 to 116.01 mm

- lens: US4828372A/embodiment-4
- source: US4828372A
- example: Illustrative Embodiment 4 (Table 7) in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 29.3 to 116.01
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Wide-angle zoom lens". It has 11 elements with
spherical surfaces only. The focal length is 29.3 to 116.01 mm. The table gives 4 positions.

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

| position | focal length | d6 | d20 |
|---|---|---|---|
| 1 | 29.3 | 45.14 | 6.682073 |
| 2 | 50 | 20.51 | 17.75421 |
| 3 | 85.01 | 6.16 | 36.46247 |
| 4 | 116.01 | 0.68 | 53.0299 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1497.05 | 1.8 | 1.835 / 43 | element 1 |
| 2 | 32.74 | 4.95 | air |  |
| 3 | 594.43 | 1.78 | 1.835 / 43 | element 2 |
| 4 | 59.55 | 5.27 | air |  |
| 5 | 56.11 | 4.3 | 1.7847 / 26.1 | element 3 |
| 6 | -370 | d6 | air |  |
| 7 | 36.58 | 5.58 | 1.48749 / 70.4 | element 4 |
| 8 | -69.18 | 0.2 | air |  |
| 9 | 25.58 | 6.6 | 1.50137 / 56.3 | element 5 |
| 10 | -60.42 | 1 | 1.84666 / 23.8 | element 6 |
| 11 | 84.06 | 22 | air |  |
| 12 | 36.46 | 4.2 | 1.48749 / 70.4 | element 7 |
| 13 | -26.01 | 0.29 | air |  |
| 14 | -22.94 | 1 | 1.8042 / 46.5 | element 8 |
| 15 | 24.88 | 6.38 | 1.6727 / 32.2 | element 9 |
| 16 | -32.5 | 1.09 | air |  |
| 17 | -21.63 | 0.8 | 1.835 / 43 | element 10 |
| 18 | -35.82 | 6.87 | air |  |
| 19 | -19.92 | 1.5 | 1.7725 / 49.6 | element 11 |
| 20 | -48.9 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.3 | mm | 0.117 | printed | Illustrative Embodiment 4 (Table 7) in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Illustrative Embodiment 4 (Table 7) in text.md |
| f_3 | focal length | position 3 | 85.01 | mm | 0.34 | printed | Illustrative Embodiment 4 (Table 7) in text.md |
| f_4 | focal length | position 4 | 116.01 | mm | 0.464 | printed | Illustrative Embodiment 4 (Table 7) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent also gives the free diameter of each surface; they are not copied here. The F-number is
  not printed.
- The last printed distance is 6.5, 17.56, 36.41, 53.52 mm. The calculated image lies 6.68 to 53.03
  mm behind the last surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
