# Zoom lens, 9 elements, 36.52 to 67.5 mm

- lens: US4828372A/embodiment-12
- source: US4828372A
- example: Illustrative Embodiment 12 (Table 23) in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.52 to 67.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Wide-angle zoom lens". It has 9 elements with
spherical surfaces only. The focal length is 36.52 to 67.5 mm. The table gives 3 positions.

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

| position | focal length | d5 | d10 | d16 |
|---|---|---|---|---|
| 1 | 36.52 | 17.37 | 5.72 | 25.54806 |
| 2 | 47.73 | 8.81 | 4.53 | 32.70114 |
| 3 | 67.5 | 0.64 | 3.6 | 44.20419 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.75 | 1.5 | 1.80518 / 25.5 | element 1 |
| 2 | 48.42 | 3.98 | air |  |
| 3 | -47.31 | 1.4 | 1.741 / 52.6 | element 2 |
| 4 | 55.72 | 2.89 | 1.84666 / 23.8 | element 3 |
| 5 | -378.06 | d5 | air |  |
| 6 | 15.09 | 4.18 | 1.58913 / 61.3 | element 4 |
| 7 | -99.8 | 0.1 | air |  |
| 8 | 16.34 | 5.63 | 1.48749 / 70.4 | element 5 |
| 9 | -16.34 | 0.99 | 1.8061 / 33.3 | element 6 |
| 10 | 21.42 | d10 | air |  |
| 11 | -10.78 | 1.72 | 1.50137 / 56.3 | element 7 |
| 12 | -9.01 | 0.1 | air |  |
| 13 | 93.4 | 1.75 | 1.69895 / 30.1 | element 8 |
| 14 | -32.37 | 1.44 | air |  |
| 15 | -9.15 | 1 | 1.48749 / 70.4 | element 9 |
| 16 | -50.09 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.52 | mm | 0.146 | printed | Illustrative Embodiment 12 (Table 23) in text.md |
| f_2 | focal length | position 2 | 47.73 | mm | 0.191 | printed | Illustrative Embodiment 12 (Table 23) in text.md |
| f_3 | focal length | position 3 | 67.5 | mm | 0.27 | printed | Illustrative Embodiment 12 (Table 23) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent also gives the free diameter of each surface; they are not copied here. The F-number is
  not printed.
- The last printed distance is 25.18, 33.54, 44.08 mm. The calculated image lies 25.55 to 44.20 mm
  behind the last surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
