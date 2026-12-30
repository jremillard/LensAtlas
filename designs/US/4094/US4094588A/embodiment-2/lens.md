# Camera lens, 7 elements, 1 mm

- lens: US4094588A/embodiment-2
- source: US4094588A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 7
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

A camera lens by Olympus Optical Co., Ltd. from the patent "Large-aperture photographic lens
system". It has 7 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.6278 | 0.1137 | 1.6204 / 60.3 | element 1 |
| 2 | 2.99 | 0.0019 | air |  |
| 3 | 0.458 | 0.0834 | 1.6935 / 50.8 | element 2 |
| 4 | 0.7235 | 0.0426 | air |  |
| 5 | 0.9466 | 0.0203 | 1.5814 / 40.8 | element 3 |
| 6 | 0.2723 | 0.3374 | air |  |
| 7 | -0.2953 | 0.0193 | 1.7552 / 27.5 | element 4 |
| 8 | 86.661 | 0.112 | 1.6935 / 53.3 | element 5 |
| 9 | -0.489 | 0.0019 | air |  |
| 10 | -1.0792 | 0.0847 | 1.8061 / 40.9 | element 6 |
| 11 | -0.4618 | 0.0023 | air |  |
| 12 | 1.8969 | 0.0575 | 1.6935 / 50.8 | element 7 |
| 13 | -2.7516 | 0.742062 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.7424 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
