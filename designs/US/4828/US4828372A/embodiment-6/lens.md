# Zoom lens, 10 elements, 29.3 to 116.02 mm

- lens: US4828372A/embodiment-6
- source: US4828372A
- example: Illustrative Embodiment 6 (Table 11) in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 29.3 to 116.02
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Wide-angle zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 29.3 to 116.02 mm. The table gives 4 positions.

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

| position | focal length | d6 | d16 | d18 |
|---|---|---|---|---|
| 1 | 29.3 | 41.67 | 0.25 | 6.721831 |
| 2 | 50 | 19.01 | 12.15 | 6.815394 |
| 3 | 85 | 5.84 | 32.42 | 6.809829 |
| 4 | 116.02 | 0.89 | 50.48 | 6.386251 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 196.37 | 2.2 | 1.7725 / 49.6 | element 1 |
| 2 | 27.3 | 10.91 | air |  |
| 3 | -79.38 | 2 | 1.48749 / 70.4 | element 2 |
| 4 | -508.48 | 0.1 | air |  |
| 5 | 51.91 | 3.15 | 1.84666 / 23.8 | element 3 |
| 6 | 140.11 | d6 | air |  |
| 7 | 46.11 | 4.45 | 1.6935 / 53.3 | element 4 |
| 8 | -75.9 | 0.2 | air |  |
| 9 | 25.45 | 5.75 | 1.48749 / 70.4 | element 5 |
| 10 | -74.42 | 1 | 1.84666 / 23.8 | element 6 |
| 11 | 62.02 | 26 | air |  |
| 12 | 150.58 | 6 | 1.593 / 35.3 | element 7 |
| 13 | -18.26 | 1.05 | 1.8061 / 40.7 | element 8 |
| 14 | -42.29 | 3.35 | air |  |
| 15 | -16.3 | 1.2 | 1.8042 / 46.5 | element 9 |
| 16 | -61.93 | d16 | air |  |
| 17 | 3765.78 | 6 | 1.62004 / 36.3 | element 10 |
| 18 | -50.68 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.3 | mm | 0.117 | printed | Illustrative Embodiment 6 (Table 11) in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Illustrative Embodiment 6 (Table 11) in text.md |
| f_3 | focal length | position 3 | 85 | mm | 0.34 | printed | Illustrative Embodiment 6 (Table 11) in text.md |
| f_4 | focal length | position 4 | 116.02 | mm | 0.464 | printed | Illustrative Embodiment 6 (Table 11) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent also gives the free diameter of each surface; they are not copied here. The F-number is
  not printed.
- The last printed distance is 6.5 mm. The calculated image lies 6.39 to 6.82 mm behind the last
  surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
