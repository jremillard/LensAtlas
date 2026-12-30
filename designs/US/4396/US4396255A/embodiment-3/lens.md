# Camera lens, 6 elements, 1 mm

- lens: US4396255A/embodiment-3
- source: US4396255A
- example: Embodiment 3, in text.md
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
- Stop: 0.1015 behind surface 6, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.546 | 0.09 | 1.713 / 53.89 | element 1 |
| 2 | 1.538 | 0.002 | air |  |
| 3 | 0.509 | 0.028 | 1.60342 / 38.01 | element 2 |
| 4 | 0.262 | 0.088 | air |  |
| 5 | 0.289 | 0.096 | 1.6825 / 44.65 | element 3 |
| 6 | 0.285 | 0.203 | air |  |
| 7 | -0.318 | 0.024 | 1.834 / 37.19 | element 4 |
| 8 | 1.352 | 0.107 | 1.6968 / 56.49 | element 5 |
| 9 | -0.377 | 0.002 | air |  |
| 10 | 5.257 | 0.088 | 1.6968 / 56.49 | element 6 |
| 11 | -0.563 | 0.900543 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.902 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
