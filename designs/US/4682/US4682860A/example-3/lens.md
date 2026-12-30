# Zoom lens, 6 elements, 40 to 60 mm

- lens: US4682860A/example-3
- source: US4682860A
- example: EXAMPLE 3 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 40 to 60
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Ultrasmall size zoom lens". It has 6 elements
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

| position | focal length | d8 | d12 |
|---|---|---|---|
| 1 | 40 | 15.288 | 9.626309 |
| 2 | 60 | 1.511 | 39.26761 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.414 | 2.804 | 1.74077 / 27.8 | element 1 |
| 2 | 264.624 | 3.773 | air |  |
| 3 | -19.878 | 1.077 | 1.80518 / 25.4 | element 2 |
| 4 | 46.025 | 1.77 | air |  |
| 5 | -286.846 | 2.96 | 1.60311 / 60.7 | element 3 |
| 6 | -18.571 | 2 | air |  |
| 7 | 112.431 | 4.101 | 1.60311 / 60.7 | element 4 |
| 8 | -27.505 | d8 | air |  |
| 9 | -26.424 | 1.941 | 1.80518 / 25.4 | element 5 |
| 10 | -21.151 | 5.656 | air |  |
| 11 | -18.807 | 1.445 | 1.60311 / 60.7 | element 6 |
| 12 | -245.004 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40 | mm | 0.16 | printed | EXAMPLE 3 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | EXAMPLE 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
