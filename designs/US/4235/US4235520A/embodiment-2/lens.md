# Camera lens, 7 elements, 1 mm, f/2

- lens: US4235520A/embodiment-2
- source: US4235520A
- example: Embodiment 2, in text.md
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
| 1 | 1.038 | 0.162 | 1.8044 / 39.62 | element 1 |
| 2 | 2.323 | 0.095 | air |  |
| 3 | 1.972 | 0.046 | 1.50137 / 56.4 | element 2 |
| 4 | 0.345 | 0.321 | air |  |
| 5 | 1.413 | 0.258 | 1.8044 / 39.62 | element 3 |
| 6 | -0.382 | 0.046 | 1.68893 / 31.08 | element 4 |
| 7 | -5.469 | 0.134 | air |  |
| 8 | -0.743 | 0.157 | 1.7847 / 26.22 | element 5 |
| 9 | 3.627 | 0.034 | air |  |
| 10 | -1.871 | 0.08 | 1.757 / 47.87 | element 6 |
| 11 | -0.589 | 0.003 | air |  |
| 12 | 3.954 | 0.082 | 1.697 / 48.51 | element 7 |
| 13 | -1.285 | 1.091803 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.089 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
