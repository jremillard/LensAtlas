# Zoom lens, 7 elements, 40 to 60 mm

- lens: US4682860A/example-2
- source: US4682860A
- example: EXAMPLE 2 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 40 to 60
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Ultrasmall size zoom lens". It has 7 elements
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

| position | focal length | d8 | d14 |
|---|---|---|---|
| 1 | 40 | 14.947 | 6.132473 |
| 2 | 60 | 1.17 | 35.77111 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.329 | 2.794 | 1.74077 / 27.8 | element 1 |
| 2 | 145.604 | 3.979 | air |  |
| 3 | -20.508 | 1.077 | 1.80518 / 25.4 | element 2 |
| 4 | 49.823 | 1.79 | air |  |
| 5 | -93.361 | 2.778 | 1.60311 / 60.7 | element 3 |
| 6 | -18.242 | 2 | air |  |
| 7 | 66.586 | 3.785 | 1.60311 / 60.7 | element 4 |
| 8 | -29.556 | d8 | air |  |
| 9 | -35.998 | 2.387 | 1.78472 / 25.7 | element 5 |
| 10 | -24.588 | 2.161 | air |  |
| 11 | -37.578 | 1.445 | 1.60311 / 60.7 | element 6 |
| 12 | -429.751 | 6.191 | air |  |
| 13 | -18.269 | 1.615 | 1.70154 / 41.1 | element 7 |
| 14 | -32.578 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40 | mm | 0.16 | printed | EXAMPLE 2 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | EXAMPLE 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
