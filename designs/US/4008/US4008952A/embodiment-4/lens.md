# Camera lens, 6 elements, 1 mm

- lens: US4008952A/embodiment-4
- source: US4008952A
- example: Embodiment 4 in text.md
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
| 1 | 0.78816 | 0.20003 | 1.72 / 50.3 | element 1 |
| 2 | 2.12468 | 0.004 | air |  |
| 3 | 0.98386 | 0.05715 | 1.51835 / 60.3 | element 2 |
| 4 | 0.36128 | 0.28096 | air |  |
| 5 | 2.69252 | 0.27296 | 1.8061 / 40.9 | element 3 |
| 6 | -4.93715 | 0.08567 | air |  |
| 7 | -0.5295 | 0.27462 | 1.78472 / 25.7 | element 4 |
| 8 | 4.55068 | 0.01938 | air |  |
| 9 | -16.67865 | 0.09939 | 1.713 / 53.9 | element 5 |
| 10 | -0.59009 | 0.00286 | air |  |
| 11 | 3.1914 | 0.08344 | 1.713 / 53.9 | element 6 |
| 12 | -1.19632 | 1.07463 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 4 in text.md |
| bf | paraxial focus from the last surface |  | 1.07463 | mm | 0.001 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 1. The image distance is the number printed as "S.k.v". The
  thicknesses add up to the printed sum 1.38046. The patent prints no F-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
