# Camera lens, 7 elements, 1 mm, f/2

- lens: US4235520A/embodiment-1
- source: US4235520A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Wide-angle retrofocus lens system". It
has 7 elements with spherical surfaces only. The focal length is 1 mm at f/2, with a half field of
32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.548 | 0.109 | 1.8044 / 39.62 | element 1 |
| 2 | 16.75 | 0.078 | air |  |
| 3 | 11.045 | 0.086 | 1.51633 / 64.15 | element 2 |
| 4 | 0.378 | 0.38 | air |  |
| 5 | 1.058 | 0.208 | 1.79952 / 42.24 | element 3 |
| 6 | -0.543 | 0.032 | 1.68893 / 31.08 | element 4 |
| 7 | 9.666 | 0.169 | air |  |
| 8 | -2.241 | 0.109 | 1.78472 / 25.71 | element 5 |
| 9 | 1.498 | 0.067 | air |  |
| 10 | -1.715 | 0.097 | 1.72916 / 54.68 | element 6 |
| 11 | -0.608 | 0.003 | air |  |
| 12 | 1.515 | 0.21 | 1.6968 / 55.52 | element 7 |
| 13 | -6.083 | 1.089716 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.089 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
