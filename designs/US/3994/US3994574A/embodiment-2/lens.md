# Camera lens, 8 elements, 1 mm

- lens: US3994574A/embodiment-2
- source: US3994574A
- example: Embodiment 2, in text.md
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
- Stop: 0.0398 behind surface 8, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0484 | 0.1225 | 1.6968 / 55.6 | element 1 |
| 2 | 6.1367 | 0.0041 | air |  |
| 3 | 0.9831 | 0.0408 | 1.6129 / 37 | element 2 |
| 4 | 0.3756 | 0.1487 | air |  |
| 5 | 2.1516 | 0.0408 | 1.6385 / 55.4 | element 3 |
| 6 | 0.59 | 0.0968 | air |  |
| 7 | 0.8522 | 0.5513 | 1.8052 / 25.4 | element 4 |
| 8 | 16.8323 | 0.0796 | air |  |
| 9 | 5.0069 | 0.1776 | 1.7292 / 54.7 | element 5 |
| 10 | -0.9993 | 0.0694 | 1.8052 / 25.4 | element 6 |
| 11 | 2.1113 | 0.0408 | air |  |
| 12 | -2.3655 | 0.0817 | 1.6968 / 55.6 | element 7 |
| 13 | -0.7024 | 0.0041 | air |  |
| 14 | -4.704 | 0.0784 | 1.6968 / 55.6 | element 8 |
| 15 | -1.0036 | 1.531191 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.5313 | mm | 0.00613 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is behind the first four lens components. The middle of the space is
  taken.
