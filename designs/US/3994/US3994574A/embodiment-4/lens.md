# Camera lens, 8 elements, 1 mm

- lens: US3994574A/embodiment-4
- source: US3994574A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 8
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

A camera lens by Olympus Optical Co., Ltd. from the patent "Wide-angle photographic lens system". It
has 8 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.041 behind surface 8, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.9159 | 0.1224 | 1.6779 / 50.7 | element 1 |
| 2 | 5.2732 | 0.0041 | air |  |
| 3 | 0.7263 | 0.0408 | 1.65016 / 39.4 | element 2 |
| 4 | 0.3793 | 0.1714 | air |  |
| 5 | 3.9613 | 0.0408 | 1.64328 / 47.9 | element 3 |
| 6 | 0.5219 | 0.0973 | air |  |
| 7 | 0.8505 | 0.5308 | 1.80518 / 25.4 | element 4 |
| 8 | 10.3139 | 0.082 | air |  |
| 9 | 1.9531 | 0.193 | 1.6935 / 53.3 | element 5 |
| 10 | -1.0077 | 0.0408 | 1.80518 / 25.4 | element 6 |
| 11 | 1.7984 | 0.0584 | air |  |
| 12 | -1.5089 | 0.0898 | 1.6779 / 53.4 | element 7 |
| 13 | -0.6176 | 0.0041 | air |  |
| 14 | -33.8252 | 0.0824 | 1.6779 / 53.4 | element 8 |
| 15 | -1.1853 | 1.54945 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.5494 | mm | 0.0062 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is behind the first four lens components. The middle of the space is
  taken.
