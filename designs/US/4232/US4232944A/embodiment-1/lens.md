# Camera lens, 6 elements, 1 mm

- lens: US4232944A/embodiment-1
- source: US4232944A
- example: Embodiment 1 in text.md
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

A camera lens by Olympus Optical Co., Ltd. from the patent "Standard photographic lens". It has 6
elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.11495 behind surface 5, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.6 | 0.0654 | 1.72 / 50.25 | element 1 |
| 2 | 1.4634 | 0.0018 | air |  |
| 3 | 0.4367 | 0.091 | 1.72 / 46.03 | element 2 |
| 4 | 1.001 | 0.0836 | 1.72022 / 29.31 | element 3 |
| 5 | 0.2776 | 0.2299 | air |  |
| 6 | -0.2723 | 0.0432 | 1.69895 / 30.12 | element 4 |
| 7 | -1.0764 | 0.0764 | 1.72 / 50.25 | element 5 |
| 8 | -0.3812 | 0.0018 | air |  |
| 9 | 3.7632 | 0.0545 | 1.6935 / 53.23 | element 6 |
| 10 | -0.6704 | 0.691 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 1 in text.md |
| bf | paraxial focus from the last surface |  | 0.691 | mm | 0.006 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 0.2676 for the radius of surface 5, also in the claims. It is 0.2776: with it
  the focal length is 1.0000 and the image distance 0.6910, as printed (1.036 and 0.743 with the
  printed value). Embodiment 2, a similar lens, has 0.278.
- The sum of all thicknesses is 0.6476 (0.648 printed).
- The table was read by an AI from the text of the patent and traced before it was taken.
