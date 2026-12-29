# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US4114992A/embodiment-3
- source: US4114992A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Variant Ernostar type long focus lens
system". It has 5 elements with spherical surfaces only. The focal length is 100 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.296 | 4.542 | 1.63854 / 55.38 | element 1 |
| 2 | 154.848 | 0.1 | air |  |
| 3 | 34.994 | 3.126 | 1.63854 / 55.38 | element 2 |
| 4 | 45.962 | 0.078 | air |  |
| 5 | 31.878 | 5.625 | 1.6935 / 50.81 | element 3 |
| 6 | 43.434 | 2.46 | air |  |
| 7 | 94.159 | 3.62 | 1.76182 / 26.55 | element 4 |
| 8 | 18.722 | 28.912 | air |  |
| 9 | 52.671 | 2.876 | 1.72151 / 29.24 | element 5 |
| 10 | 125.503 | 42.484923 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 42.489 | mm | 0.17 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
