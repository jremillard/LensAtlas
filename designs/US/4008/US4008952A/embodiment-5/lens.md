# Camera lens, 6 elements, 1 mm

- lens: US4008952A/embodiment-5
- source: US4008952A
- example: Embodiment 5 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Retrofocus-type lens system". It has 6
elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.54727 | 0.11265 | 1.7432 / 49.4 | element 1 |
| 2 | 1.42131 | 0.00282 | air |  |
| 3 | 0.62407 | 0.04224 | 1.51454 / 54.7 | element 2 |
| 4 | 0.27143 | 0.14335 | air |  |
| 5 | -7.49458 | 0.37287 | 1.80518 / 25.4 | element 3 |
| 6 | -1.25726 | 0.05604 | air |  |
| 7 | -0.36042 | 0.13997 | 1.80518 / 25.4 | element 4 |
| 8 | -4.60381 | 0.02619 | air |  |
| 9 | -1.1872 | 0.06928 | 1.63854 / 55.4 | element 5 |
| 10 | -0.40325 | 0.00282 | air |  |
| 11 | 37.32366 | 0.06421 | 1.63854 / 55.4 | element 6 |
| 12 | -0.63641 | 1.08719 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 5 in text.md |
| bf | paraxial focus from the last surface |  | 1.08719 | mm | 0.001 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 1. The image distance is the number printed as "S.k.v". The
  thicknesses add up to the printed sum 1.03244. The patent prints no F-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
