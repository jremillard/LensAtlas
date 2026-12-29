# Camera lens, 7 elements, 100 mm

- lens: US4145117A/embodiment-4
- source: US4145117A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: not given
- half_field_deg: 37.65
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Retrofocus type wide angle lens system".
It has 7 elements with spherical surfaces only. The focal length is 100 mm, with a half field of
37.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 37.65 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.107 | 15.18 | 1.66998 / 39.3 | element 1 |
| 2 | 183.814 | 0.54 | air |  |
| 3 | 96.44 | 4.25 | 1.62299 / 58.1 | element 2 |
| 4 | 39.523 | 18.26 | air |  |
| 5 | 110.648 | 4.46 | 1.58913 / 61.1 | element 3 |
| 6 | 47.323 | 16.1 | air |  |
| 7 | 83.628 | 46.71 | 1.72 / 50.3 | element 4 |
| 8 | -87.641 | 10.66 | air |  |
| 9 | -81.8 | 7.37 | 1.78472 / 25.7 | element 5 |
| 10 | 181.467 | 6.61 | air |  |
| 11 | -115.168 | 8.57 | 1.65844 / 50.9 | element 6 |
| 12 | -53.575 | 0.36 | air |  |
| 13 | 776.916 | 8.93 | 1.62299 / 58.1 | element 7 |
| 14 | -104.038 | 134.642725 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 134.643 | mm | 0.539 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
