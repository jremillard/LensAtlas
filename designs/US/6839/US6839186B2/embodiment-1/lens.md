# Camera lens, 8 elements, 100 mm

- lens: US6839186B2/embodiment-1
- source: US6839186B2
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Large numerical aperture objective
lens and night vision optical device using the same". It has 8 elements with spherical surfaces
only. The focal length is 100 mm.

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
| 1 | 119.31 | 6.57 | 1.618 / 63.4 | element 1 |
| 2 | 485.62 | 0.65 | air |  |
| 3 | 52.817 | 12.13 | 1.618 / 63.4 | element 2 |
| 4 | 156.4 | 0.65 | air |  |
| 5 | 53.877 | 3.52 | 1.805 / 25.5 | element 3 |
| 6 | 32.007 | 11.67 | 1.697 / 55.5 | element 4 |
| 7 | 61.614 | 6.78 | air |  |
| 8 | 243.47 | 2.41 | 1.593 / 35.5 | element 5 |
| 9 | 29.356 | 65.6 | air |  |
| 10 | 20.254 | 10.85 | 1.773 / 49.6 | element 6 |
| 11 | -40.175 | 2.26 | 1.689 / 31.2 | element 7 |
| 12 | 24.872 | 6.15 | air |  |
| 13 | infinity | 5.09 | 1.498 / 65.1 | element 8 |
| 14 | infinity | 0.03613073 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
