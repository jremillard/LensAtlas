# Camera lens, 7 elements, 100 mm, f/2.8

- lens: US4145117A/embodiment-10
- source: US4145117A
- example: Embodiment 10, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 37.65
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Retrofocus type wide angle lens system".
It has 7 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half
field of 37.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.65 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 278.824 | 10.71 | 1.6668 / 33 | element 1 |
| 2 | 825.707 | 0.36 | air |  |
| 3 | 137.645 | 4.29 | 1.62299 / 58.1 | element 2 |
| 4 | 48.169 | 13.81 | air |  |
| 5 | 64.038 | 5.36 | 1.62299 / 58.1 | element 3 |
| 6 | 45.757 | 35.75 | air |  |
| 7 | 94.347 | 35.68 | 1.72 / 43.7 | element 4 |
| 8 | -127.738 | 16.88 | air |  |
| 9 | -95.728 | 3.57 | 1.78472 / 25.7 | element 5 |
| 10 | 138.197 | 5.89 | air |  |
| 11 | -165.938 | 7.86 | 1.62299 / 58.1 | element 6 |
| 12 | -57.784 | 0.36 | air |  |
| 13 | 537.175 | 8.93 | 1.63854 / 55.4 | element 7 |
| 14 | -116.911 | 138.171746 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 10 in text.md |
| bf | paraxial focus from the last surface of the table |  | 138.18 | mm | 0.553 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
