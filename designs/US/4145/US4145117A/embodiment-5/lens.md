# Camera lens, 7 elements, 100 mm

- lens: US4145117A/embodiment-5
- source: US4145117A
- example: Embodiment 5, in text.md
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
| 1 | 90.027 | 15.18 | 1.66755 / 41.9 | element 1 |
| 2 | 173.14 | 0.54 | air |  |
| 3 | 92.752 | 4.4 | 1.62299 / 58.1 | element 2 |
| 4 | 39.52 | 21.75 | air |  |
| 5 | 109.052 | 4.65 | 1.58913 / 61.1 | element 3 |
| 6 | 49.27 | 24.07 | air |  |
| 7 | 93.375 | 41.21 | 1.697 / 48.5 | element 4 |
| 8 | -89.102 | 10.07 | air |  |
| 9 | -75.911 | 7.35 | 1.7847 / 26.2 | element 5 |
| 10 | 176.357 | 6.61 | air |  |
| 11 | -107.514 | 8.57 | 1.65844 / 50.9 | element 6 |
| 12 | -54.04 | 0.36 | air |  |
| 13 | 394.659 | 8.93 | 1.62299 / 58.1 | element 7 |
| 14 | -102.607 | 134.287687 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 134.289 | mm | 0.537 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
