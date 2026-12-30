# Zoom lens, 8 elements, 40 to 60 mm

- lens: US4682860A/example-1
- source: US4682860A
- example: EXAMPLE 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 40 to 60
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Ultrasmall size zoom lens". It has 8 elements
with spherical surfaces only. The focal length is 40 to 60 mm. The table gives 2 positions.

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

| position | focal length | d10 | d16 |
|---|---|---|---|
| 1 | 40 | 14.5511 | 5.360165 |
| 2 | 60 | 0.7736 | 35.00133 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.848 | 3 | 1.62588 / 35.7 | element 1 |
| 2 | -156.733 | 4.114 | air |  |
| 3 | -20.564 | 1.623 | 1.80518 / 25.4 | element 2 |
| 4 | 126.036 | 1.5 | air |  |
| 5 | -25.326 | 3 | 1.60311 / 60.7 | element 3 |
| 6 | -18.917 | 2.465 | air |  |
| 7 | -108.301 | 2.473 | 1.60311 / 60.7 | element 4 |
| 8 | -27.153 | 0.085 | air |  |
| 9 | 71.705 | 2.448 | 1.60311 / 60.7 | element 5 |
| 10 | -55.851 | d10 | air |  |
| 11 | -43.935 | 2.618 | 1.7552 / 27.5 | element 6 |
| 12 | -27.477 | 3.689 | air |  |
| 13 | -28.851 | 1.445 | 1.65844 / 50.9 | element 7 |
| 14 | -214.464 | 6.638 | air |  |
| 15 | -23.055 | 1.615 | 1.70154 / 41.1 | element 8 |
| 16 | -37.823 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40 | mm | 0.16 | printed | EXAMPLE 1 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | EXAMPLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
