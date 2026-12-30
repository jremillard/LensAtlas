# Zoom lens, 5 elements, 40 to 60 mm

- lens: US4682860A/example-4
- source: US4682860A
- example: EXAMPLE 4 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 40 to 60
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Ultrasmall size zoom lens". It has 5 elements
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

| position | focal length | d6 | d10 |
|---|---|---|---|
| 1 | 40 | 14.612 | 8.765164 |
| 2 | 60 | 0.835 | 38.40438 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.757 | 4.458 | 1.74077 / 27.8 | element 1 |
| 2 | -98.135 | 0.522 | air |  |
| 3 | -32.722 | 1.077 | 1.80518 / 25.4 | element 2 |
| 4 | 14.045 | 3.579 | air |  |
| 5 | 36.074 | 6.847 | 1.60311 / 60.7 | element 3 |
| 6 | -17.744 | d6 | air |  |
| 7 | -26.408 | 3.256 | 1.78472 / 25.7 | element 4 |
| 8 | -20.186 | 5.407 | air |  |
| 9 | -17.427 | 1.615 | 1.70154 / 41.1 | element 5 |
| 10 | -84.051 | d10 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40 | mm | 0.16 | printed | EXAMPLE 4 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | EXAMPLE 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
