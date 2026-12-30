# Camera lens, 7 elements, 1 mm

- lens: US4008952A/embodiment-3
- source: US4008952A
- example: Embodiment 3 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Retrofocus-type lens system". It has 7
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
| 1 | 0.77899 | 0.1099 | 1.72 / 43.7 | element 1 |
| 2 | 2.21704 | 0.00351 | air |  |
| 3 | 0.99337 | 0.05263 | 1.51835 / 60.3 | element 2 |
| 4 | 0.25837 | 0.21618 | air |  |
| 5 | 2.37382 | 0.25923 | 1.78472 / 25.7 | element 3 |
| 6 | -19.16816 | 0.0607 | air |  |
| 7 | -1.31411 | 0.05263 | 1.78472 / 25.7 | element 4 |
| 8 | 0.79942 | 0.14716 | 1.7859 / 44.1 | element 5 |
| 9 | 9.96285 | 0.01898 | air |  |
| 10 | -1.94162 | 0.08362 | 1.67 / 57.3 | element 6 |
| 11 | -0.45292 | 0.00351 | air |  |
| 12 | -3.10087 | 0.07274 | 1.67 / 57.3 | element 7 |
| 13 | -1.06628 | 1.31587 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 3 in text.md |
| bf | paraxial focus from the last surface |  | 1.31587 | mm | 0.001 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 1. The image distance is the number printed as "S.k.v". The
  thicknesses add up to the printed sum 1.08079. The patent prints no F-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
