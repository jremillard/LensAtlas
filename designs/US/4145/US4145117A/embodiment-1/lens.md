# Camera lens, 7 elements, 100 mm

- lens: US4145117A/embodiment-1
- source: US4145117A
- example: Embodiment 1, in text.md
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
| 1 | 103.386 | 15.18 | 1.66466 / 35.8 | element 1 |
| 2 | 198.802 | 1.79 | air |  |
| 3 | 115.085 | 4.34 | 1.58913 / 61.1 | element 2 |
| 4 | 43.978 | 16.15 | air |  |
| 5 | 97.732 | 4.31 | 1.62299 / 58.1 | element 3 |
| 6 | 40.676 | 18.25 | air |  |
| 7 | 82.085 | 46.71 | 1.6935 / 50.8 | element 4 |
| 8 | -87.969 | 10.7 | air |  |
| 9 | -83.344 | 7.44 | 1.78472 / 25.7 | element 5 |
| 10 | 190.721 | 6.61 | air |  |
| 11 | -115.253 | 8.57 | 1.65844 / 50.9 | element 6 |
| 12 | -50.919 | 0.36 | air |  |
| 13 | 513.004 | 8.93 | 1.62299 / 58.1 | element 7 |
| 14 | -121.111 | 134.278212 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 134.282 | mm | 0.537 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
