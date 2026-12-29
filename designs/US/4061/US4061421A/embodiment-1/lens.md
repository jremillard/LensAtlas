# Camera lens, 11 elements, 1 mm

- lens: US4061421A/embodiment-1
- source: US4061421A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 11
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

A camera lens by Olympus Optical Co., Ltd. from the patent "Retrofocus type lens system having
ultra-wide angle of view". It has 11 elements with spherical surfaces only. The focal length is 1
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.05275 behind surface 13, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.9603 | 0.2435 | 1.6516 / 58.7 | element 1 |
| 2 | 3.6956 | 0.0054 | air |  |
| 3 | 1.3287 | 0.0812 | 1.8061 / 40.9 | element 2 |
| 4 | 0.6476 | 0.3884 | air |  |
| 5 | 1.2674 | 0.0541 | 1.8061 / 40.9 | element 3 |
| 6 | 0.6552 | 0.1477 | air |  |
| 7 | 6.2049 | 0.1823 | 1.78472 / 25.7 | element 4 |
| 8 | -10.4225 | 0.0054 | air |  |
| 9 | 1.1 | 0.0541 | 1.6675 / 41.9 | element 5 |
| 10 | 0.5763 | 0.0741 | air |  |
| 11 | 1.4141 | 0.0812 | 1.757 / 47.9 | element 6 |
| 12 | 0.5532 | 0.5843 | 1.64769 / 33.8 | element 7 |
| 13 | -0.7845 | 0.1055 | air |  |
| 14 | -1.6733 | 0.3706 | 1.7432 / 49.4 | element 8 |
| 15 | -0.7836 | 0.0812 | 1.80518 / 25.4 | element 9 |
| 16 | 3.7807 | 0.0438 | air |  |
| 17 | -1.9328 | 0.1353 | 1.618 / 63.4 | element 10 |
| 18 | -0.7769 | 0.0054 | air |  |
| 19 | -5.9327 | 0.1515 | 1.618 / 63.4 | element 11 |
| 20 | -1.173 | 2.015352 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_element1 | focal length of element 1 in air |  | 6.07 | mm | 0.0486 | printed | lens table of Embodiment 1 in text.md |
| f_element4 | focal length of element 4 in air |  | 4.98 | mm | 0.0398 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 2.0154 | mm | 0.00806 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the sixth and the seventh lens component. The middle of the
  space is taken.
