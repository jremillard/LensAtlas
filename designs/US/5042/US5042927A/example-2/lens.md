# Zoom lens, 11 elements, 82.8 to 193.01 mm

- lens: US5042927A/example-2
- source: US5042927A
- example: Example 2 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82.8 to 193.01
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 11 elements with
spherical surfaces only. The focal length is 82.8 to 193.01 mm. The table gives 3 positions.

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

| position | focal length | d4 | d7 | d10 | d13 | d18 |
|---|---|---|---|---|---|---|
| 1 | 82.8 | 1.86 | 28.14 | 0.45 | 15.51 | 39.98961 |
| 2 | 135.11 | 25.29 | 14.12 | 13.11 | 8.62 | 43.74491 |
| 3 | 193.01 | 39.16 | 4.31 | 18.3 | 0.85 | 53.30208 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47 | 1.8 | 1.80518 / 25.4 | element 1 |
| 2 | 35.83 | 0.33 | air |  |
| 3 | 38.06 | 5 | 1.60311 / 60.7 | element 2 |
| 4 | 635.05 | d4 | air |  |
| 5 | -48.21 | 1 | 1.834 / 37.2 | element 3 |
| 6 | 26.07 | 2.8 | 1.84666 / 23.9 | element 4 |
| 7 | 454.86 | d7 | air |  |
| 8 | 111.79 | 1 | 1.84666 / 23.9 | element 5 |
| 9 | 32.21 | 4.9 | 1.60311 / 60.7 | element 6 |
| 10 | -36.41 | d10 | air |  |
| 11 | 27.44 | 4.6 | 1.51118 / 51 | element 7 |
| 12 | -52.08 | 1 | 1.70154 / 41.2 | element 8 |
| 13 | 476.11 | d13 | air |  |
| 14 | -174.26 | 1 | 1.7725 / 49.6 | element 9 |
| 15 | 27.3 | 3.9 | 1.69895 / 30.1 | element 10 |
| 16 | -28.43 | 1.33 | air |  |
| 17 | -27.74 | 1.1 | 1.83481 / 42.7 | element 11 |
| 18 | 38.84 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.8 | mm | 0.331 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 135.11 | mm | 0.54 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 193.01 | mm | 0.772 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal lengths are 0.4 % shorter than the printed ones at all positions. One digit
  in the group of surfaces 8 to 10 would explain it (radius 32.11 of surface 9 or -36.46 of surface
  10), the numbers here are as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
