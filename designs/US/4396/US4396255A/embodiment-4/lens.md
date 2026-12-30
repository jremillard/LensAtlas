# Camera lens, 6 elements, 1 mm

- lens: US4396255A/embodiment-4
- source: US4396255A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Standard photographic lens system". It
has 6 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.1075 behind surface 6, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.56 | 0.089 | 1.72 / 43.7 | element 1 |
| 2 | 1.462 | 0.002 | air |  |
| 3 | 0.495 | 0.029 | 1.62004 / 36.25 | element 2 |
| 4 | 0.275 | 0.106 | air |  |
| 5 | 0.298 | 0.093 | 1.6825 / 44.65 | element 3 |
| 6 | 0.285 | 0.215 | air |  |
| 7 | -0.309 | 0.023 | 1.78472 / 25.71 | element 4 |
| 8 | 1.736 | 0.106 | 1.70154 / 41.1 | element 5 |
| 9 | -0.37 | 0.002 | air |  |
| 10 | 6.881 | 0.087 | 1.7352 / 41.08 | element 6 |
| 11 | -0.642 | 0.893863 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.89 | mm | 0.006 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
