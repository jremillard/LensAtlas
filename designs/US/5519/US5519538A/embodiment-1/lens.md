# Camera lens, 11 elements, 39 mm, f/4

- lens: US5519538A/embodiment-1
- source: US5519538A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39
- f_number: 4
- half_field_deg: 29
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens for preventing image
from being blurred". It has 11 elements with spherical surfaces only. The focal length is 39 mm at
f/4, with a half field of 29 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -70 | 1.5 | 1.834 / 37.2 | element 1 |
| 2 | 47 | 0.51 | air |  |
| 3 | 43.2 | 5.47 | 1.58913 / 61.2 | element 2 |
| 4 | -43.2 | 0.1 | air |  |
| 5 | 30.75 | 3.18 | 1.58913 / 61.2 | element 3 |
| 6 | 152.239 | 3.5 | air |  |
| 7 | -25.97 | 1.2 | 1.83481 / 42.7 | element 4 |
| 8 | 21.73 | 3.09 | 1.80518 / 25.4 | element 5 |
| 9 | -86.431 | 6.07 | air |  |
| 10 | 47.859 | 6.68 | 1.51633 / 64.1 | element 6 |
| 11 | -11.97 | 1.35 | 1.80518 / 25.4 | element 7 |
| 12 | -22.263 | 0.1 | air |  |
| 13 | 213.954 | 1.9 | 1.58913 / 61.2 | element 8 |
| 14 | -36.9 | 13.36 | air |  |
| 15 | -102 | 3.8 | 1.80518 / 25.4 | element 9 |
| 16 | -23.205 | 1.76 | air |  |
| 17 | -24.23 | 1.3 | 1.834 / 37.2 | element 10 |
| 18 | 575.504 | 3.93 | air |  |
| 19 | -15.8 | 1.4 | 1.7725 / 49.6 | element 11 |
| 20 | -67.049 | 1 | air |  |
| 21 | infinity | 2 | 1.49 / 56 |  |
| 22 | infinity | 6.455912 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39 | mm | 0.156 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 6.45 | mm | 0.0258 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 14 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
