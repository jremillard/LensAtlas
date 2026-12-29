# Telephoto lens, 14 elements, 300.023 mm, f/4.1

- lens: US6618197B1/example-2
- source: US6618197B1
- example: Example 2, in text.md
- type: telephoto lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300.023
- f_number: 4.1
- half_field_deg: 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Image stabilizing system". It has 14
elements with spherical surfaces only. The focal length is 300.023 mm at f/4.1, with a half field of
4.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 190.726 | 9.5 | 1.43875 / 95 | element 1 |
| 2 | -169.51 | 1 | air |  |
| 3 | 125.758 | 6.7 | 1.48749 / 70.2 | element 2 |
| 4 | 2432.674 | 4 | air |  |
| 5 | -211.341 | 3.5 | 1.8061 / 41 | element 3 |
| 6 | 485.633 | 45 | air |  |
| 7 | 81.384 | 6.8 | 1.48749 / 70.2 | element 4 |
| 8 | -1094.089 | 0.3 | air |  |
| 9 | 54.434 | 3 | 1.6727 / 32.1 | element 5 |
| 10 | 44.828 | 22 | air |  |
| 11 | 477.097 | 3 | 1.80518 / 25.4 | element 6 |
| 12 | -263.332 | 2 | 1.6968 / 55.5 | element 7 |
| 13 | 81.665 | 25.5 | air |  |
| 14 | 69.592 | 1.6 | 1.84666 / 23.9 | element 8 |
| 15 | 31.391 | 5.8 | 1.60323 / 42.3 | element 9 |
| 16 | -197.241 | 7 | air |  |
| 17 | 58.469 | 4 | 1.80518 / 25.4 | element 10 |
| 18 | -109.373 | 1.5 | 1.6968 / 55.5 | element 11 |
| 19 | 26.918 | 5.2 | air |  |
| 20 | -57.599 | 1.5 | 1.7725 / 49.6 | element 12 |
| 21 | 111.442 | 1.5 | air |  |
| 22 | 54.121 | 7.8 | 1.6968 / 55.5 | element 13 |
| 23 | -36.944 | 1.8 | 1.85026 / 32.3 | element 14 |
| 24 | -88.676 | 80.004186 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300.02301 | mm | 1.2 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
