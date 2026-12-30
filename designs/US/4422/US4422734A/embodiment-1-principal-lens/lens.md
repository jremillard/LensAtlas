# Camera lens, 4 elements, 100 mm

- lens: US4422734A/embodiment-1-principal-lens
- source: US4422734A
- example: First Embodiment in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Photographic lens system having an
auxiliary lens". It has 4 elements with spherical surfaces only. The focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 7. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.595 | 10.717 | 1.7725 / 49.6 | element 1 |
| 2 | 109.667 | 3.089 | air |  |
| 3 | -158.806 | 5.266 | 1.72151 / 29.2 | element 2 |
| 4 | 32.754 | 3.555 | air |  |
| 5 | 260.171 | 2.054 | 1.58144 / 40.7 | element 3 |
| 6 | 38.414 | 8.584 | 1.8061 / 40.9 | element 4 |
| 7 | -77.985 | 78.75617 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | First Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aperture lies behind this lens, 4.213 mm behind surface 7.
- The principal lens of the second embodiment is the same.
- The table was read by an AI from the text of the patent and traced before it was taken.
