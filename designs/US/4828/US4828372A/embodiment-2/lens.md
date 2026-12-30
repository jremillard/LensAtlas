# Zoom lens, 10 elements, 29.3 to 115.99 mm

- lens: US4828372A/embodiment-2
- source: US4828372A
- example: Illustrative Embodiment 2 (Table 3) in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 29.3 to 115.99
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Wide-angle zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 29.3 to 115.99 mm. The table gives 4 positions.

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
| 1 | 29.3 | 43.28 | 0.25 | 6.690656 |
| 2 | 50 | 20.74 | 12.1 | 6.744471 |
| 3 | 84.99 | 7.62 | 32.22 | 6.74093 |
| 4 | 115.99 | 2.7 | 50.2 | 6.229262 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150.63 | 1.8 | 1.7725 / 49.6 | element 1 |
| 2 | 26.16 | 10.32 | air |  |
| 3 | -76.64 | 1.78 | 1.58913 / 61.3 | element 2 |
| 4 | -216.81 | 0.1 | air |  |
| 5 | 47.79 | 3.04 | 1.84666 / 23.8 | element 3 |
| 6 | 111.59 | d6 | air |  |
| 7 | 45.49 | 4.75 | 1.6935 / 53.3 | element 4 |
| 8 | -73.96 | 0.2 | air |  |
| 9 | 24.86 | 6.03 | 1.48749 / 70.4 | element 5 |
| 10 | -69.88 | 1 | 1.84666 / 23.8 | element 6 |
| 11 | 58.02 | 23.51 | air |  |
| 12 | 80.55 | 1.27 | 1.8042 / 46.5 | element 7 |
| 13 | 21.98 | 5.2 | 1.6398 / 34.6 | element 8 |
| 14 | -95.84 | 5.02 | air |  |
| 15 | -14.6 | 1.2 | 1.7725 / 49.6 | element 9 |
| 16 | -43.85 | d16 | air |  |
| 17 | 548.05 | 6.1 | 1.5168 / 64.2 | element 10 |
| 18 | -47.25 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.3 | mm | 0.117 | printed | Illustrative Embodiment 2 (Table 3) in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Illustrative Embodiment 2 (Table 3) in text.md |
| f_3 | focal length | position 3 | 84.99 | mm | 0.34 | printed | Illustrative Embodiment 2 (Table 3) in text.md |
| f_4 | focal length | position 4 | 115.99 | mm | 0.464 | printed | Illustrative Embodiment 2 (Table 3) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent also gives the free diameter of each surface; they are not copied here. The F-number is
  not printed.
- The last printed distance is 6.48 mm. The calculated image lies 6.23 to 6.74 mm behind the last
  surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
