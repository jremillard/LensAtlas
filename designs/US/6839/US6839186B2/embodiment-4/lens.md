# Camera lens, 8 elements, 100.1 mm

- lens: US6839186B2/embodiment-4
- source: US6839186B2
- example: Embodiment 4 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100.1
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Large numerical aperture objective
lens and night vision optical device using the same". It has 8 elements with spherical surfaces
only. The focal length is 100.1 mm.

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

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.362 | 7.59 | 1.618 / 63.3 | element 1 |
| 2 | 358.61 | 0.93 | air |  |
| 3 | 50.24 | 10.37 | 1.618 / 63.3 | element 2 |
| 4 | 144.75 | 0.28 | air |  |
| 5 | 47.014 | 3.24 | 1.805 / 25.4 | element 3 |
| 6 | 29.706 | 11.19 | 1.667 / 48.3 | element 4 |
| 7 | 55.105 | 11.18 | air |  |
| 8 | 175.09 | 2.03 | 1.805 / 25.4 | element 5 |
| 9 | 26.165 | 50.07 | air |  |
| 10 | 19.786 | 7.78 | 1.786 / 44.2 | element 6 |
| 11 | -136.36 | 3.81 | 1.648 / 33.8 | element 7 |
| 12 | 26.236 | 6.95 | air |  |
| 13 | infinity | 5.05 | 1.487 / 70.4 | element 8 |
| 14 | infinity | 0.04141579 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100.1 | mm | 0.4 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
