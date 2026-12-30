# Zoom lens, 11 elements, 29.3 to 116 mm

- lens: US4828372A/embodiment-5
- source: US4828372A
- example: Illustrative Embodiment 5 (Table 9) in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 29.3 to 116
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Wide-angle zoom lens". It has 11 elements with
spherical surfaces only. The focal length is 29.3 to 116 mm. The table gives 4 positions.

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
| 1 | 29.3 | 46.22 | 24.14 | 6.656435 |
| 2 | 50 | 21.3 | 23.11 | 18.23338 |
| 3 | 85 | 6.38 | 22.53 | 37.09744 |
| 4 | 116 | 0.68 | 22.2 | 53.79337 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -278.18 | 1.8 | 1.835 / 43 | element 1 |
| 2 | 37.82 | 3.89 | air |  |
| 3 | 238.35 | 1.8 | 1.834 / 37.3 | element 2 |
| 4 | 62.99 | 6.54 | air |  |
| 5 | 60.92 | 4.06 | 1.80518 / 25.5 | element 3 |
| 6 | -731.43 | d6 | air |  |
| 7 | 38.66 | 5.89 | 1.51742 / 52.2 | element 4 |
| 8 | -62.93 | 0.2 | air |  |
| 9 | 27.72 | 6.72 | 1.50137 / 56.3 | element 5 |
| 10 | -49.55 | 1 | 1.84666 / 23.8 | element 6 |
| 11 | 79.47 | d11 | air |  |
| 12 | 30.16 | 4.31 | 1.48749 / 70.4 | element 7 |
| 13 | -39.52 | 0.2 | air |  |
| 14 | -40.93 | 1 | 1.8042 / 46.5 | element 8 |
| 15 | 19.23 | 7.56 | 1.6398 / 34.6 | element 9 |
| 16 | -28.45 | 1.04 | air |  |
| 17 | -20.44 | 1 | 1.835 / 43 | element 10 |
| 18 | -41.77 | 5.01 | air |  |
| 19 | -19.52 | 1.5 | 1.7725 / 49.6 | element 11 |
| 20 | -61.52 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.3 | mm | 0.117 | printed | Illustrative Embodiment 5 (Table 9) in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Illustrative Embodiment 5 (Table 9) in text.md |
| f_3 | focal length | position 3 | 85 | mm | 0.34 | printed | Illustrative Embodiment 5 (Table 9) in text.md |
| f_4 | focal length | position 4 | 116 | mm | 0.464 | printed | Illustrative Embodiment 5 (Table 9) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent also gives the free diameter of each surface; they are not copied here. The F-number is
  not printed.
- The last printed distance is 6.5, 18.04, 36.98, 54.25 mm. The calculated image lies 6.66 to 53.79
  mm behind the last surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
