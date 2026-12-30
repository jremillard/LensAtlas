# Camera lens, 5 elements, 100 mm

- lens: US4422734A/embodiment-3-principal-lens
- source: US4422734A
- example: Third Embodiment in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Photographic lens system having an
auxiliary lens". It has 5 elements with spherical surfaces only. The focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 9. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.242 | 7.75 | 1.62299 / 58.2 | element 1 |
| 2 | 67.482 | 0.25 | air |  |
| 3 | 40.812 | 6.75 | 1.6935 / 53.2 | element 2 |
| 4 | 67.275 | 3.06 | air |  |
| 5 | -183.915 | 2.5 | 1.64769 / 33.8 | element 3 |
| 6 | 30.195 | 5.75 | air |  |
| 7 | 91.52 | 6.75 | 1.7725 / 49.6 | element 4 |
| 8 | -38.475 | 2.5 | 1.53172 / 48.9 | element 5 |
| 9 | -221.272 | 74.0873 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Third Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aperture lies behind this lens, 3.625 mm behind surface 9.
- The table was read by an AI from the text of the patent and traced before it was taken.
