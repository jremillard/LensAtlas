# Camera lens, 6 elements, 1 mm

- lens: US4008952A/embodiment-2
- source: US4008952A
- example: Embodiment 2 in text.md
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
| 1 | 0.98629 | 0.10574 | 1.7432 / 49.4 | element 1 |
| 2 | 2.1862 | 0.00353 | air |  |
| 3 | 0.64888 | 0.05287 | 1.51835 / 60.3 | element 2 |
| 4 | 0.2728 | 0.19667 | air |  |
| 5 | 8.13576 | 0.45926 | 1.80518 / 25.4 | element 3 |
| 6 | -2.38235 | 0.07049 | air |  |
| 7 | -0.56679 | 0.04406 | 1.78472 / 25.7 | element 4 |
| 8 | -115.8307 | 0.02679 | air |  |
| 9 | -2.28218 | 0.0719 | 1.67 / 57.3 | element 5 |
| 10 | -0.446 | 0.00353 | air |  |
| 11 | -3.07504 | 0.0793 | 1.67 / 57.3 | element 6 |
| 12 | -0.67634 | 1.31739 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 2 in text.md |
| bf | paraxial focus from the last surface |  | 1.31739 | mm | 0.001 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 1. The image distance is the number printed as "S.k.v". The
  thicknesses add up to the printed sum 1.11414. The patent prints no F-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
