# Zoom lens, 12 elements, 102 to 292.83 mm

- lens: US5042927A/example-5
- source: US5042927A
- example: Example 5 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 102 to 292.83
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 12 elements with
spherical surfaces only. The focal length is 102 to 292.83 mm. The table gives 3 positions.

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

| position | focal length | d5 | d9 | d13 | d16 | d21 |
|---|---|---|---|---|---|---|
| 1 | 102 | 4.31 | 23.68 | 2.65 | 25.98 | 38.64583 |
| 2 | 163.98 | 28.81 | 12.36 | 13.97 | 17.38 | 47.22418 |
| 3 | 292.83 | 54.31 | 5.35 | 20.98 | 1.18 | 63.40264 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.2 | 7 | 1.48749 / 70.2 | element 1 |
| 2 | -514.49 | 0.2 | air |  |
| 3 | 95.55 | 6 | 1.48749 / 70.2 | element 2 |
| 4 | -259.79 | 2 | 1.80518 / 25.4 | element 3 |
| 5 | 521.41 | d5 | air |  |
| 6 | -56.22 | 1.6 | 1.7725 / 49.6 | element 4 |
| 7 | 30.41 | 2.83 | air |  |
| 8 | 37.12 | 4.5 | 1.65896 / 32.2 | element 5 |
| 9 | -134.48 | d9 | air |  |
| 10 | -679.31 | 1.5 | 1.84666 / 23.9 | element 6 |
| 11 | 82.83 | 2.6 | air |  |
| 12 | 81.94 | 5.6 | 1.53215 / 43.7 | element 7 |
| 13 | -35.32 | d13 | air |  |
| 14 | 45.93 | 6 | 1.51263 / 85.4 | element 8 |
| 15 | -30.97 | 1.4 | 1.834 / 37.2 | element 9 |
| 16 | -67.2 | d16 | air |  |
| 17 | -154.25 | 1.2 | 1.883 / 40.8 | element 10 |
| 18 | 38.68 | 1.7 | air |  |
| 19 | -692.12 | 3 | 1.76182 / 26.5 | element 11 |
| 20 | -23.73 | 1.1 | 1.7725 / 49.6 | element 12 |
| 21 | 800 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102 | mm | 0.408 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 163.98 | mm | 0.656 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 292.83 | mm | 1.17 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the index of the first lens is 1.48749, the patent text has 1.80518. The Abbe
  number 70.2 belongs to 1.48749, and with it all three printed focal lengths follow within 0.01 %
  and the image stays at one place.
- The table was read by an AI from the text of the patent and traced before it was taken.
